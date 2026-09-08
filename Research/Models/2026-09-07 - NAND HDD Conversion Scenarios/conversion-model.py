#!/usr/bin/env python3
"""Conditional 2030 supply cohorts; the 6 September demand model stays frozen.

Only Python's standard library is required. Output is exclusive-create.
Conversion is a share of 2026 annual production throughput, including replacement
lines housed in new buildings; it is neither plant count nor installed storage.
No annual supply phasing, market-clearing elasticity or probability is invented.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

SOURCE_HASH = "12fadb2a358a16adc03a8e122cb46cfde3970a72a81847c06a4cb23189e4ef6c"
DEFAULT_SOURCE = Path(__file__).resolve().parent.parent / "2026-09-06 - NAND HDD 2030/model-results.json"
CONVERSIONS = (0.0, 0.05, 0.10, 0.20, 0.50, 1.0)
NAND_DENSITIES = (1.6, 2.0)
HDD_NEW_TB = (40.0, 50.0)
NAND_NET_WAFER_GROWTH = 0.20


def nand_output(base, growth, converted, density):
    return base * ((1 - converted) + converted * density + growth * density)


def hdd_output(units0, units1, tb0, converted, new_tb, legacy):
    return units0 * (1 - converted) * tb0 + (units0 * converted + units1 - units0) * new_tb + legacy


def close(a, b):
    assert math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), (a, b)


def build(source):
    raw = source.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCE_HASH, "Frozen source differs; do not silently change demand."
    original = json.loads(raw)
    opening, ending = original["market"][0], original["market"][-1]
    assert opening["year"] == 2026 and ending["year"] == 2030
    n0 = opening["nand_supply_raw_eb"]
    h0 = opening["hdd_supply_eb"]
    u0 = opening["hdd_nearline_units_m"]
    u1 = ending["hdd_nearline_units_m"]
    tb0 = opening["hdd_nearline_average_tb"]
    legacy = ending["hdd_legacy_eb"]
    close(n0, 1200)
    close(h0, 2050)
    close(u1, 90 * 1.02**4)
    close(legacy, 150 * 0.9**4)
    # Preserve all original annual demand and media-increment fields exactly.
    demand = [{k: v for k, v in row.items() if k == "year" or "demand" in k or "incremental_eb" in k}
              for row in original["market"]]
    names = sorted(k.removesuffix("_nand_total_demand_eb") for k in ending if k.endswith("_nand_total_demand_eb"))
    supplies = []
    for r in CONVERSIONS:
        for d in NAND_DENSITIES:
            s = nand_output(n0, NAND_NET_WAFER_GROWTH, r, d)
            close(s, n0 * (1 + NAND_NET_WAFER_GROWTH*d + r*(d-1)))
            supplies.append({"medium": "nand", "case": f"r{r:.2f}_d{d:.1f}",
                "limited_case": r in (0.05, 0.10), "converted_fraction_2026": r,
                "new_cohort_capacity_multiple": d, "net_physical_units_growth": NAND_NET_WAFER_GROWTH,
                "supply_2030_eb": s, "unchanged_cohort_eb": n0*(1-r),
                "converted_cohort_eb": n0*r*d, "added_cohort_eb": n0*NAND_NET_WAFER_GROWTH*d,
                "legacy_eb": 0.0, "weighted_capacity_multiple": (s/n0)/(1+NAND_NET_WAFER_GROWTH)})
        for t in HDD_NEW_TB:
            s = hdd_output(u0, u1, tb0, r, t, legacy)
            supplies.append({"medium": "hdd", "case": f"r{r:.2f}_tb{t:.0f}",
                "limited_case": r in (0.05, 0.10), "converted_fraction_2026": r,
                "new_cohort_capacity_multiple": t/tb0, "net_physical_units_growth": u1/u0-1,
                "supply_2030_eb": s, "unchanged_cohort_eb": u0*(1-r)*tb0,
                "converted_cohort_eb": u0*r*t, "added_cohort_eb": (u1-u0)*t,
                "legacy_eb": legacy, "weighted_capacity_multiple": ((s-legacy)/u1)/tb0})
    for m, s in [("nand", ending["nand_supply_raw_eb"]), ("hdd", ending["hdd_supply_eb"])]:
        supplies.append({"medium": m, "case": "original_broad_conversion_benchmark", "limited_case": False,
                         "supply_2030_eb": s})
    balances = []
    ranges = {}
    for row in supplies:
        m, s = row["medium"], row["supply_2030_eb"]
        start_supply = n0 if m == "nand" else h0
        start_demand = opening["nand_demand_base_raw_eb"] if m == "nand" else opening["hdd_demand_base_eb"]
        row["supply_growth_pct"] = 100*(s/start_supply-1)
        row["supply_cagr_pct"] = 100*((s/start_supply)**0.25-1)
        row["demand_growth_to_absorb_pct"] = 100*(s/start_demand-1)
        row["demand_cagr_to_absorb_pct"] = 100*((s/start_demand)**0.25-1)
        if "unchanged_cohort_eb" in row:
            close(s, sum(row[k] for k in ("unchanged_cohort_eb", "converted_cohort_eb", "added_cohort_eb", "legacy_eb")))
        for name in names:
            d = ending[f"{name}_{m}_total_demand_eb"]
            balances.append({"medium": m, "supply_case": row["case"], "demand_case": name,
                "supply_2030_eb": s, "demand_2030_eb": d, "demand_minus_supply_eb": d-s,
                "sufficiency_pct": 100*(s/d-1)})
    for m in ("nand", "hdd"):
        subset = [r for r in supplies if r["medium"] == m and r["limited_case"]]
        ranges[m] = {"supply_low_eb": min(r["supply_2030_eb"] for r in subset),
                     "supply_high_eb": max(r["supply_2030_eb"] for r in subset),
                     "supply_cagr_low_pct": min(r["supply_cagr_pct"] for r in subset),
                     "supply_cagr_high_pct": max(r["supply_cagr_pct"] for r in subset),
                     "demand_cagr_to_absorb_low_pct": min(r["demand_cagr_to_absorb_pct"] for r in subset),
                     "demand_cagr_to_absorb_high_pct": max(r["demand_cagr_to_absorb_pct"] for r in subset)}
    conversion_requirements = []
    for name in ("embedded_allowance", "central", "mass_adoption"):
        nd, hd = ending[f"{name}_nand_total_demand_eb"], ending[f"{name}_hdd_total_demand_eb"]
        for d in NAND_DENSITIES:
            r = (nd/n0-1-NAND_NET_WAFER_GROWTH*d)/(d-1)
            close(nand_output(n0, NAND_NET_WAFER_GROWTH, r, d), nd)
            conversion_requirements.append({"medium": "nand", "demand_case": name,
                "new_cohort_multiple": d, "required_conversion_fraction": r, "feasible_within_existing_base": 0 <= r <= 1})
        for t in HDD_NEW_TB:
            r = (hd-legacy-u0*tb0-(u1-u0)*t)/(u0*(t-tb0))
            close(hdd_output(u0, u1, tb0, r, t, legacy), hd)
            conversion_requirements.append({"medium": "hdd", "demand_case": name,
                "new_cohort_tb": t, "required_conversion_fraction": r, "feasible_within_existing_base": 0 <= r <= 1})
    # Identity, no-conversion, unit-multiple and full-conversion boundary tests.
    close(nand_output(n0, 0, 0, 2), n0)
    close(nand_output(n0, 0.2, 0.8, 1), n0*1.2)
    close(nand_output(n0, 0.2, 1, 2), n0*1.2*2)
    close(nand_output(n0, 0.2, 0.05, 1.6), 1620)
    close(nand_output(n0, 0.2, 0.10, 2), 1800)
    close(hdd_output(u0, u0, tb0, 0, 50, 150), h0)
    close(hdd_output(u0, u1, tb0, 1, 50, legacy), u1*50+legacy)
    close(hdd_output(u0, u1, tb0, 0.05, 40, legacy), 2380.170776)
    close(hdd_output(u0, u1, tb0, 0.10, 50, legacy), 2629.35972)
    for row, old in zip(demand, original["market"]):
        assert all(old[k] == value for k, value in row.items())
    assert hashlib.sha256(source.read_bytes()).hexdigest() == SOURCE_HASH
    return {"as_of": "2026-09-07", "source": str(source), "source_sha256": SOURCE_HASH,
        "status": "conditional scenarios, not a probability-weighted industry base forecast",
        "units": "annual decimal EB; NAND good array bits; HDD marketed capacity",
        "timing": "2030 full-year average throughput; no 2027-29 supply phasing assumed",
        "parameters": {"nand_net_wafer_growth_2026_2030": NAND_NET_WAFER_GROWTH,
            "conversions_of_2026_throughput": CONVERSIONS, "nand_new_good_bits_multiples": NAND_DENSITIES,
            "hdd_new_cohort_tb": HDD_NEW_TB, "hdd_nearline_units_2026_m": u0,
            "hdd_nearline_units_2030_m": u1, "hdd_legacy_2030_eb": legacy,
            "original_demand_parameters": original["parameters"]},
        "annual_demand_unchanged": demand, "supply_cohorts": supplies, "balances_2030": balances,
        "limited_ranges": ranges, "conversion_required_to_clear": conversion_requirements,
        "tests": "PASS: cohort accounting, boundary identities, frozen demand, source hash, conversion inversions"}


def csv_text(rows):
    import io
    out = io.StringIO(newline="")
    fields = list(dict.fromkeys(k for row in rows for k in row))
    writer = csv.DictWriter(out, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.source.is_absolute() or not args.output.is_absolute():
        parser.error("source and output paths must be absolute")
    result = build(args.source)
    payloads = {"model-results.json": json.dumps(result, indent=2)+"\n",
        "supply-cohorts.csv": csv_text(result["supply_cohorts"]),
        "2030-balance.csv": csv_text(result["balances_2030"]),
        "demand-paths.csv": csv_text(result["annual_demand_unchanged"])}
    for name in payloads:
        if (args.output/name).exists():
            parser.error(f"Refusing to overwrite {(args.output/name)}")
    args.output.mkdir(parents=True, exist_ok=True)
    for name, payload in payloads.items():
        with (args.output/name).open("x") as f:
            f.write(payload)
    print(json.dumps({"tests": result["tests"], "limited_ranges": result["limited_ranges"],
                      "files_created": [str(args.output/name) for name in payloads]}, indent=2))


if __name__ == "__main__":
    main()
