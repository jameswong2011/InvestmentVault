#!/usr/bin/env python3
"""Disclosure ledger and conditional endpoint audit, not a fitted global forecast.

Standard library only. Refuses to overwrite outputs. Undisclosed capacity is
None (blank in CSV), never zero. Capex, floorspace and component units are not
automatically converted into net array wafers or finished HDD units.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent.parent
SOURCE = ROOT / "Research/Models/2026-09-06 - NAND HDD 2030/model-results.json"
SOURCE_HASH = "12fadb2a358a16adc03a8e122cb46cfde3970a72a81847c06a4cb23189e4ef6c"
URL = {
    "micron_sg": "https://micron.gcs-web.com/news-releases/news-release-details/micron-breaks-ground-advanced-wafer-fabrication-facility",
    "micron_nodes": "https://s25.q4cdn.com/621799436/files/doc_financials/2026/q3/Q3-FY26-Prepared-Remarks.pdf",
    "sk_master": "https://news.skhynix.com/en/fact-07/",
    "sk_m17": "https://news.skhynix.com/en/fab-facility-investment-2026/",
    "dalian_initial": "https://zdnet.co.kr/view/?no=20260824150803",
    "dalian_design": "https://www.tomshardware.com/pc-components/ssds/sk-hynix-to-expand-production-capacity-in-china-as-it-mulls-solidigm-ipo-report-claims-second-phase-of-fab-could-boost-local-production-by-50-percent",
    "sk_nodes": "https://news.skhynix.com/en/sk-hynix-starts-mass-production-of-world-first-321-high-nand/",
    "k2_open": "https://www.kioxia.com/en-jp/about/news/2025/20250930-1.html",
    "k2_node": "https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html",
    "k3": "https://www.kioxia.com/en-jp/about/news/2026/20260827-2.html",
    "jv_master": "https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-27-kioxia-and-sandisk-to-invest-over-31-billion-in-japan-extending-leadership-in-memory-industry",
    "jv_filing": "https://www.sec.gov/Archives/edgar/data/2023554/000162828026057406/sndk-20260703.htm",
    "jv_nodes": "https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026",
    "samsung_p5": "https://finance.yahoo.com/news/samsung-electronics-add-chip-production-085256389.html",
    "samsung_retire": "https://www.thelec.net/news/articleView.html?idxno=5592",
    "samsung_nodes": "https://news.samsungsemiconductor.com/global/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/",
    "ymtc": "https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690",
    "stx_filing": "https://www.sec.gov/Archives/edgar/data/1137789/000113778926000159/stx-20260703.htm",
    "stx_call": "https://s24.q4cdn.com/101481333/files/doc_financials/2026/q4/STX-US-CORRECTED-TRANSCRIPT-Seagate-Technology-Holdings-PlcSTXUS-Q4-2026-Earnings-Call-28-ET-PM-27-07-2026-2026-07-27-0.pdf",
    "stx_heads": "https://www.seagate.com/stories/articles/seagate-and-invest-northern-ireland-strengthen-collaboration-to-spur-data-storage-innovation-and-boost-economy-pr/",
    "wd_thailand": "https://www.mfa.go.th/en/content/western-digital-2024-en",
    "wd_filing": "https://www.sec.gov/Archives/edgar/data/106040/000162828026057139/wdc-20260703.htm",
    "wd_nodes": "https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-02-03-western-digital-accelerates-storage-innovation-for-ai-era",
    "toshiba_prior": "https://www.global.toshiba/content/dam/toshiba/ww/ir/corporate/pr/pdf/tpr20220208_4e.pdf",
    "toshiba_nodes": "https://www.toshiba-storage.com/wp/wp-content/uploads/2026/03/TOSHIBA_Article-Storage-Trends-2026.pdf",
    "resonac": "https://uk.marketscreener.com/news/resonac-expanding-hard-disk-media-production-capacity-in-response-to-growing-storage-demand-towar-ce7f5bd8dd8af220",
    "hoya": "https://www.hoya.com/wp-content/uploads/2026/05/FY25-Q4-Transcript_E.pdf",
    "tdk": "https://www.tdk.com/en/ir/ir_events/conference/2027/1q_qa.html",
    "nhk": "https://www.nhkspg.co.jp/hubfs/nhkspg.co.jp/pdf/news/management_business/2026/20260716.pdf",
    "jx": "https://www.jx-nmm.com/english/newsrelease/fy2026/20260611_02.html",
    "nitto": "https://www.moneydj.com/kmdj/news/newsviewer.aspx?a=c288e13a-ff81-4fd2-a694-5013f5fce10a",
    "winbond": "https://www.winbond.com.tw/export/sites/winbond/about-winbond/investor/financial-information/annual-report/report/2024-Winbond-Annual-Report_Final_EN.pdf",
    "macronix": "https://www.macronix.com/en-us/about/Pages/company-overview.aspx",
    "nidec": "https://www.nidec.com/en/corporate/network/factory/",
    "minebea": "https://minebeamitsumi.com/english/product/rotary/1181998_6224.html",
}


def project(pid, medium, supplier, asset, timing, capacity, classification,
            source_keys, note, gross_low=None, gross_high=None, parent=None):
    return dict(project_id=pid, medium=medium, supplier=supplier, asset=asset,
                timing=timing, disclosed_capacity_or_budget=capacity,
                evidence_class=classification, source_urls=" | ".join(URL[k] for k in source_keys),
                gross_reported_array_wpm_low=gross_low,
                gross_reported_array_wpm_high=gross_high,
                firm_net_array_wpm_2030=None, firm_net_finished_hdd_units_2030=None,
                parent_program=parent, model_treatment=note)


PROJECTS = [
    project("N01", "NAND", "Micron", "New Singapore NAND fab", "Initial output H2 2028; investment over ten years", "$24bn; ultimate 700,000 sq ft cleanroom; WPM undisclosed", "company", ["micron_sg"], "Demand-phased capacity and technology transitions; no dollars-to-WPM estimate. Separate HBM packaging excluded."),
    project("N02", "NAND", "Micron", "Existing Singapore node migration", "G9 ramp 2026; next node volume H2 2027", "No share of 2026 wafers migrating by 2030 disclosed", "company", ["micron_nodes"], "Existing-footprint migration predates new fab. Use good-bit cohort, not all-base geometric multiplier."),
    project("N03", "NAND", "SK hynix", "Cheongju M17", "Construction 2027; first cleanroom Dec 2028; operations H1 2029", "KRW19.1tn initial construction/infrastructure; 680,000 sq m total floor area; WPM undisclosed", "company", ["sk_m17", "sk_master"], "Within KRW80tn M17 masterplan, itself within KRW100tn Cheongju plan. KRW20tn other/packaging not NAND wafers."),
    project("N04", "NAND", "SK hynix / Solidigm", "Dalian phase 2", "Tools H2 2026; initial production H1 2027 reported", "30,000 WPM initial equipment investment versus 50,000 WPM eventual phase design", "reported; not company-confirmed throughput", ["dalian_initial", "dalian_design"], "Alternative phase descriptions, not 80,000 WPM. Existing roughly 100,000 WPM belongs in baseline. Ramp/yield/licensing unresolved.", 30000, 50000),
    project("N05", "NAND", "SK hynix", "Existing Korean NAND node migration", "321-layer TLC mass production announced 2024; customer supply from 2025", "59% productivity improvement versus 238-layer platform; post-2026 conversion WPM undisclosed", "company", ["sk_nodes"], "Already partly in starting mix; do not re-add entire node benefit after 2026. Productivity not an independently measured WPM uplift."),
    project("N06", "NAND", "Kioxia / Sandisk", "Kitakami K2", "Opened Sep 2025; meaningful output H1 2026; BiCS10 production July 2026", "Net WPM undisclosed", "company and filing", ["k2_open", "k2_node", "jv_filing"], "July 2026 was a node-production milestone, not a second opening. Part in baseline; conversion/replacement cleanroom, not entirely new wafers.", parent="N08"),
    project("N07", "NAND", "Kioxia / Sandisk", "Kitakami K3", "Operations FY2029 target", "WPM and tool ramp undisclosed", "company", ["k3"], "Late-period project; count shared fab once; no assumption of full-year mature 2030 nameplate.", parent="N08"),
    project("N08", "NAND", "Kioxia / Sandisk", "Japan JV umbrella programme", "Investment through 2032", "Over $31bn / JPY5tn combined, contingent on support", "company", ["jv_master"], "Umbrella budget, not another fab and not $31bn per partner. Includes Yokkaichi/Kitakami infrastructure and technology; no additive WPM."),
    project("N09", "NAND", "Kioxia / Sandisk", "K1/Y7 and shared production conversions", "Ongoing; BiCS8/9/10 migration", "BiCS9 reuses BiCS8 array; BiCS10 QLC density +60% versus BiCS8", "company and filing", ["jv_filing", "jv_nodes"], "Replacement output belongs to conversion, not net wafer addition. Kioxia/Sandisk physical production counted once.", parent="N08"),
    project("N10", "NAND", "Samsung", "Pyeongtaek P4/P5 and further shells", "P5 memory production 2028 announced", "NAND allocation and net WPM undisclosed", "company statement via Reuters; allocation unresolved", ["samsung_p5"], "Unallocated memory shell is optional NAND supply, not firm NAND throughput. Do not count DRAM/HBM or renamed P5 Fab2/P6 twice."),
    project("N11", "NAND", "Samsung", "Xi'an X2 V9 conversion", "Reported H1 2026 conversion; more tools H2 2027", "40,000-50,000 WPM affected", "reported", ["dalian_initial"], "Retrofit exposure, not new wafer capacity; H1 2026 work overlaps starting baseline. Future V10 uplift is separate product roadmap."),
    project("N12", "NAND", "Samsung", "V10 bonded NAND across future production", "Technology disclosed August 2026; site-weighted ramp undisclosed", "Over 400 layers; density +58% versus V9", "company", ["samsung_nodes"], "Product density not whole-industry good bits; separate peripheral/array wafers under bonding."),
    project("N13", "NAND", "Samsung", "Hwaseong Line 12 NAND exit / DRAM conversion", "Reported 2026", "NAND retirement WPM comparable to model denominator undisclosed", "reported", ["samsung_retire"], "Do not blindly deduct planar/older capacity from a 3D-array-equivalent base that may already exclude it."),
    project("N14", "NAND", "YMTC", "Third Wuhan fab", "Late 2026 start; 50,000 WPM during 2027; eventual 100,000", "50,000 ramp milestone; 100,000 eventual design WPM", "Reuters source reporting", ["ymtc"], "Use either ramp or mature phase, not both. Existing two fabs roughly 200,000 WPM already baseline. Good output/NAND allocation uncertain.", 50000, 100000),
    project("N15", "NAND", "YMTC", "Fourth and fifth planned fabs", "No firm operation dates", "100,000 WPM design each; combined 200,000", "Reuters source reporting", ["ymtc"], "Undated outer case only. Three new fabs INCLUDES N14; not three more on top of it; possible DRAM allocation.", 200000, 200000),
    project("N16", "NAND tail", "Winbond / Macronix", "Specialty NAND and mixed-product fabs", "Existing facilities and prior investments", "No verified net bulk-3D-NAND 2030 WPM addition", "scope check; incomplete forward allocation", ["winbond", "macronix"], "NOR/specialty DRAM/planar NAND capacity cannot be added one-for-one to this bulk 3D-NAND model. Unallocated tail retained as unknown."),
    project("H01", "HDD", "Seagate", "Existing heads/media/assembly network and HAMR conversion", "2026-27 migration; FY2027 capex up", "Capex target 4-6% revenue; net finished-unit increment undisclosed", "filing and company-hosted transcript", ["stx_filing", "stx_call"], "40% nearline EB HAMR exiting FY2026; 70% FY2027 target on track. Heads/media content +15-20% with flat units; EB share is not unit share."),
    project("H02", "HDD component", "Seagate", "Springtown next-generation heads/photonics", "2025 programme over five years; later extension is same project", "GBP115m", "company", ["stx_heads"], "Existing-site development/expansion, not disclosed incremental completed HDD units.", parent="H01"),
    project("H03", "HDD", "Western Digital", "Thailand existing-site expansion", "THB23.5bn investment confirmed 2024; ramp allocation unresolved", "THB23.5bn; finished drive units undisclosed", "government confirmation", ["wd_thailand"], "Some already in 2026 baseline. Not additive to corporate capex as a separate production stream."),
    project("H04", "HDD", "Western Digital", "Head/media capacity, automation and ePMR/HAMR migration", "40 TB UltraSMR ePMR H2 2026; HAMR ramp 2027", "FY2026 capex $418m; FY2027 higher; 4-6% revenue target over next five years", "filing and company", ["wd_filing", "wd_nodes"], "Shared architecture allows conversion. 100 TB roadmap is not 2030 shipment-weighted average; unit increment undisclosed."),
    project("H05", "HDD", "Toshiba", "Philippines expansion and second China production base", "Prior target: FY2020 to FY2025", "Nearline production capacity approximately doubled versus FY2020 target", "historical company plan", ["toshiba_prior"], "Do not reapply historical doubling to 2026-2030; completion/output not independently verified in this review."),
    project("H06", "HDD", "Toshiba", "MAMR, higher platter count and later HAMR", "40 TB, 12 platters targeted 2027", "No global unit addition or factory migration percentage", "company", ["toshiba_nodes"], "Storage-intensity roadmap. Density can rise without HAMR; mature shipment yield and customer mix still matter."),
    project("H07", "HDD component", "Resonac", "Singapore disk-media expansion / Taiwan equipment relocation", "New lines sequentially from 2027; full-rate date unspecified", "160m to 210m disks/year, +31.25%", "company release syndicated unaltered", ["resonac"], "Existing/idle space and moved tools; component growth, not finished-drive units. Avoid counting relocated Taiwan tools twice."),
    project("H08", "HDD component", "HOYA", "Laos tool fill plus new Vietnam glass-substrate fab", "Laos 2026-27; Vietnam operations/revenue FY2028", "JPY50bn Vietnam phase one; eventual concept 1.5x one existing Vietnam plant; initial phase less than half", "company transcript", ["hoya"], "Not 1.5x global HOYA capacity. Glass may replace aluminium during HAMR transition, without adding drives."),
    project("H09", "HDD component", "TDK", "HDD heads and suspensions", "Wafer-start ramp and investment disclosed 2026", "No numerical incremental wafer starts or head/suspension capacity", "company Q&A", ["tdk"], "Supports migration and component intensity; total TDK capex is not HDD-specific, and head wafers are not NAND wafers."),
    project("H10", "HDD component", "NHK Spring", "Wellgrow Thailand suspension inspection building and equipment", "Building completion Dec 2027; equipment phased", "JPY15bn building within JPY35bn total programme; site capacity up to 1.6x", "company", ["nhk"], "Inspection consolidation frees existing space. Not JPY50bn combined, not 60% global HDD unit growth."),
    project("H11", "HDD component", "JX Advanced Metals", "Isohara HDD magnetic sputtering targets", "Phased start H2 FY2026", "Incremental quantity and capex undisclosed", "company", ["jx"], "Material capacity supports disk-media manufacturing; not independent drive-unit capacity."),
    project("H12", "HDD component", "Nitto Denko", "CISFLEX flexible suspension circuits", "Through FY2028 versus FY2025 base", "Reported JPY28bn; capacity +40%; older JPY43bn reports have unresolved perimeter", "Nikkei reporting via MoneyDJ; primary plan not verified", ["nitto"], "Reported watch item only; do not add conflicting budgets or convert flexible-circuit growth into finished drives."),
    project("H13", "HDD component", "Nidec / MinebeaMitsumi", "Spindle motor manufacturing", "Existing regional network", "No quantified new HDD-specific unit capacity verified in review", "scope check", ["nidec", "minebea"], "No evidence found is not proof of no investment; exclude unrelated automotive/general motor factories."),
]


def close(a, b):
    assert math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-8), (a, b)


def build():
    raw = SOURCE.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCE_HASH
    old = json.loads(raw)
    a, z = old["market"][0], old["market"][-1]
    n0, h0, w0 = a["nand_supply_raw_eb"], a["hdd_supply_eb"], a["nand_array_wpm"]
    u0, u1, t0, legacy = a["hdd_nearline_units_m"], z["hdd_nearline_units_m"], a["hdd_nearline_average_tb"], z["hdd_legacy_eb"]
    dn0 = a["nand_demand_base_raw_eb"]
    g = 0.20
    def ns(r, d): return n0 * (1 + g*d + r*(d-1))
    def hs(r, t, u=u1): return u0*(1-r)*t0 + (u0*r+u-u0)*t + legacy
    demand = {
        "segmented_moderation_sensitivity": {"nand": dn0*(0.5*1.20**4+0.5*1.05**4), "hdd": 1900*1.15**4+150*0.90**4},
        "original_strong_demand": {"nand": z["nand_demand_base_raw_eb"], "hdd": z["hdd_demand_base_eb"]},
        "original_strong_plus_central_media": {"nand": z["central_nand_total_demand_eb"], "hdd": z["central_hdd_total_demand_eb"]},
        "original_strong_plus_mass_media": {"nand": z["mass_adoption_nand_total_demand_eb"], "hdd": z["mass_adoption_hdd_total_demand_eb"]},
    }
    rows, balances = [], []
    for r in (0.05, 0.10, 0.25, 0.50, 0.75):
        for d in (1.6, 2.0):
            s = ns(r, d)
            rows.append(dict(medium="nand", converted_fraction=r, new_density_multiple=d, new_cohort_tb=None,
                             physical_growth=g, supply_2030_eb=s, weighted_intensity_multiple=s/n0/(1+g)))
        for u in (u0, u1):
            for t in (40.0, 50.0):
                s = hs(r,t,u)
                rows.append(dict(medium="hdd", converted_fraction=r, new_density_multiple=None, new_cohort_tb=t,
                                 physical_growth=u/u0-1, supply_2030_eb=s, weighted_intensity_multiple=(s-legacy)/u/t0))
    for row in rows:
        medium, s = row["medium"], row["supply_2030_eb"]
        start = n0 if medium == "nand" else h0
        start_d = dn0 if medium == "nand" else h0
        row.update(supply_growth_pct=100*(s/start-1), supply_cagr_pct=100*((s/start)**0.25-1),
                   demand_growth_to_absorb_pct=100*(s/start_d-1), demand_cagr_to_absorb_pct=100*((s/start_d)**0.25-1))
        for name, pair in demand.items():
            d = pair[medium]
            balances.append(dict(**row, demand_case=name, demand_2030_eb=d, sufficiency_pct=100*(s/d-1), demand_minus_supply_eb=d-s))
    requirements=[]
    for name,pair in demand.items():
        for density in (1.6,2.0):
            r=(pair["nand"]/n0-1-g*density)/(density-1)
            close(ns(r,density),pair["nand"])
            requirements.append(dict(medium="nand",demand_case=name,new_cohort_intensity=density,required_conversion_fraction=r,feasible=0<=r<=1))
        for t in (40.0,50.0):
            r=(pair["hdd"]-legacy-u0*t0-(u1-u0)*t)/(u0*(t-t0))
            close(hs(r,t),pair["hdd"])
            requirements.append(dict(medium="hdd",demand_case=name,new_cohort_intensity=t,required_conversion_fraction=r,feasible=0<=r<=1))
    bridges=[]
    for name,y_low,y_high in [("YMTC third-fab 2027 ramp",50000,50000), ("YMTC third fab eventual design",100000,100000), ("All three new YMTC fabs eventual design, not firm 2030",300000,300000)]:
        low,high=y_low+30000,y_high+50000
        bridges.append(dict(case=name,gross_reported_wpm_low=low,gross_reported_wpm_high=high,
                            share_starting_base_pct_low=100*low/w0,share_starting_base_pct_high=100*high/w0,
                            original_net_target_wpm=g*w0,residual_to_net_target_wpm_low=g*w0-high,
                            residual_to_net_target_wpm_high=g*w0-low,
                            warning="Gross reported project phases, NOT verified net supply or a lower bound; baseline overlap, offsets, ramps and unquantified projects unresolved."))
    component=dict(resonac_disk_capacity_growth_pct=100*(210/160-1),
                   drive_equivalents_start_m=160/10, drive_equivalents_end_m=210/12,
                   drive_equivalent_growth_pct=100*((210/12)/(160/10)-1),
                   warning="Illustrative 10-to-12 platters, ignores mix/quality/other bottlenecks; not a drive forecast.")
    eb_to_units=[]
    for pmr in (20,28):
        e=0.70; hamr=40
        unit_share=(e/hamr)/(e/hamr+(1-e)/pmr)
        close(unit_share*hamr/(unit_share*hamr+(1-unit_share)*pmr),e)
        eb_to_units.append(dict(hamr_eb_share=e,hamr_tb_assumed=hamr,other_tb_assumed=pmr,implied_unit_share=unit_share))
    close(ns(.05,1.6),1620);close(ns(.10,2),1800)
    close(hs(.05,40),2380.170776);close(hs(.10,50),2629.35972)
    close(ns(.50,1.6),1944);close(ns(.50,2),2280)
    close(component["drive_equivalent_growth_pct"],9.375)
    assert len({p["project_id"] for p in PROJECTS})==len(PROJECTS)
    assert all(p["firm_net_array_wpm_2030"] is None and p["firm_net_finished_hdd_units_2030"] is None for p in PROJECTS)
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_HASH
    return dict(as_of="2026-09-07",status="Disclosure audit with conditional sensitivities; no probability-weighted base case",
                source=str(SOURCE),source_sha256=SOURCE_HASH,
                units="Decimal EB/year; NAND good array bits; HDD marketed capacity; 2030 full-year-average throughput, not exit nameplate",
                starting_calibration=dict(nand_eb=n0,hdd_eb=h0,nand_array_wpm=w0,nearline_units_m=u0,nearline_tb=t0),
                unverified_retained_assumptions=dict(net_nand_wafers_growth=g,nearline_unit_growth=u1/u0-1,new_nand_good_bits_multiples=[1.6,2.0],new_nearline_tb=[40,50]),
                demand_cases_2030_eb=demand,reported_wafer_bridges=bridges,supply_sensitivities=rows,
                balances=balances,conversion_requirements=requirements,component_example=component,hamr_share_conversion=eb_to_units,
                original_output_benchmarks=dict(nand_eb=z["nand_supply_raw_eb"],hdd_eb=z["hdd_supply_eb"]),
                projects=PROJECTS,tests="PASS: frozen source, original endpoint reproduction, cohort identities, inverse requirements, share denominators, unique projects; unknowns remain null")


def csv_text(rows):
    buf=io.StringIO(newline=""); fields=list(dict.fromkeys(k for row in rows for k in row))
    writer=csv.DictWriter(buf,fieldnames=fields);writer.writeheader();writer.writerows(rows)
    return buf.getvalue()


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    if not a.output.is_absolute():p.error("Output path must be absolute")
    result=build()
    outputs={"model-results.json":json.dumps(result,indent=2)+"\n","project-ledger.csv":csv_text(result["projects"]),
             "wafer-bridge.csv":csv_text(result["reported_wafer_bridges"]),"supply-sensitivities.csv":csv_text(result["supply_sensitivities"]),
             "2030-balance.csv":csv_text(result["balances"]),"conversion-requirements.csv":csv_text(result["conversion_requirements"])}
    for name in outputs:
        if (a.output/name).exists():p.error(f"Refusing to overwrite {a.output/name}")
    a.output.mkdir(parents=True,exist_ok=True)
    for name,body in outputs.items():
        with (a.output/name).open("x") as f:f.write(body)
    print(json.dumps({"tests":result["tests"],"projects":len(PROJECTS),"cases":len(result["supply_sensitivities"]),
                      "demand":result["demand_cases_2030_eb"],"requirements":result["conversion_requirements"][:4],
                      "files_created":[str(a.output/n) for n in outputs]},indent=2))


if __name__=="__main__":main()
