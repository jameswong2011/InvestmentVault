#!/usr/bin/env python3
"""Historical-informed migration scenarios, not observed industry retrofit rates.

Frozen predecessor demand/throughput calibration. No annual density compounding,
no addition of project-ledger capacity on top of the aggregate net-growth input.
Only conversion timing is specified for 2027-30; annual supply is NOT forecast.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

VAULT = Path(__file__).resolve().parents[3]
SOURCE = VAULT / 'Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/model-results.json'
SOURCE_HASH = '6ab93bd06754152ffd8c4d911aefbc3d422f375823f1a865d400c3a84137db4f'

def close(a, b):
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-7), (a, b)

def migration(a, k):
    start = 1 - (1-a)**(k-1)
    end = 1 - (1-a)**k
    return start, end, (start+end)/2

def build():
    raw = SOURCE.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCE_HASH
    old = json.loads(raw)
    base = old['starting_calibration']
    inputs = old['unverified_retained_assumptions']
    n0, h0 = base['nand_eb'], base['hdd_eb']
    u0, t0 = base['nearline_units_m'], base['nearline_tb']
    u1 = u0 * (1 + inputs['nearline_unit_growth'])
    g = inputs['net_nand_wafers_growth']
    legacy = (h0-u0*t0)*0.9**4
    def supply(m, r, d):
        if m == 'nand':
            unchanged, converted, addition = n0*(1-r), n0*r*d, n0*g*d
            return unchanged+converted+addition, unchanged, converted, addition, 0
        unchanged, converted, addition = u0*(1-r)*t0, u0*r*d, (u1-u0)*d
        return unchanged+converted+addition+legacy, unchanged, converted, addition, legacy
    paths, rows, balances = [], [], []
    for m, rates, densities in [('nand', [.20,.25,.30], [1.6,1.8,2.0]), ('hdd',[.15,.20,.25],[40.,45.,50.])]:
        for a in rates:
            for k in range(1,5):
                start, end, avg = migration(a,k)
                paths.append(dict(medium=m, year=2026+k, annual_fraction_of_remaining_old_throughput=a,
                    converted_fraction_start=start, converted_fraction_exit=end, converted_fraction_average=avg,
                    intra_year_convention='linear conversion within year; arithmetic endpoint average'))
            _, end, avg = migration(a,4)
            for d in densities:
                s, unchanged, converted, addition, tail = supply(m,avg,d)
                exit_s = supply(m,end,d)[0]
                case = 'central' if a==rates[1] and d==densities[1] else ('low_corner' if a==rates[0] and d==densities[0] else ('high_corner' if a==rates[-1] and d==densities[-1] else 'sensitivity'))
                start_supply = n0 if m=='nand' else h0
                start_demand = n0/.955 if m=='nand' else h0
                row = dict(medium=m, case=case, annual_conversion_rate=a, converted_fraction_average=avg,
                    converted_fraction_exit=end, intensity=d, supply_2030_eb=s,
                    exit_conversion_run_rate_at_retained_throughput_eb=exit_s,
                    unconverted_existing_eb=unchanged, converted_existing_eb=converted,
                    net_additions_eb=addition, legacy_eb=tail,
                    supply_growth_pct=100*(s/start_supply-1), supply_cagr_pct=100*((s/start_supply)**.25-1),
                    demand_cagr_to_absorb_pct=100*((s/start_demand)**.25-1),
                    weighted_intensity=s/n0/(1+g) if m=='nand' else (s-legacy)/u1)
                close(s,unchanged+converted+addition+tail)
                assert end>=avg>=0 and end<=1 and exit_s>=s
                rows.append(row)
                for name, demand in old['demand_cases_2030_eb'].items():
                    target=demand[m]
                    balances.append(dict(**row,demand_case=name,demand_2030_eb=target,
                        sufficiency_pct=100*(s/target-1),demand_minus_supply_eb=target-s))
    central = {m:next(r for r in rows if r['medium']==m and r['case']=='central') for m in ['nand','hdd']}
    bounds = {m:{'low':min(r['supply_2030_eb'] for r in rows if r['medium']==m),
                 'high':max(r['supply_2030_eb'] for r in rows if r['medium']==m)} for m in ['nand','hdd']}
    close(central['nand']['supply_2030_eb'],2237.625)
    close(central['hdd']['supply_2030_eb'],3491.545248)
    close(supply('nand',.05,1.6)[0],1620)
    close(supply('hdd',.10,50)[0],2629.35972)
    # Mixing an exit conversion share into annual supply would overstate output.
    close(central['nand']['exit_conversion_run_rate_at_retained_throughput_eb']-central['nand']['supply_2030_eb'],50.625)
    shares = dict(central_nand_pct=100*central['nand']['supply_2030_eb']/sum(x['supply_2030_eb'] for x in central.values()),
                  low_nand_pct=100*bounds['nand']['low']/(bounds['nand']['low']+bounds['hdd']['high']),
                  high_nand_pct=100*bounds['nand']['high']/(bounds['nand']['high']+bounds['hdd']['low']))
    assert len(paths)==24 and len(rows)==18 and len(balances)==72
    return dict(as_of='2026-09-08', status='Historically informed planning assumptions, not an empirically fitted industry forecast',
        source=str(SOURCE), source_sha256=SOURCE_HASH, units='Decimal EB/year; 2030 annual-average throughput and conversion',
        starting_calibration=base, retained_throughput_assumptions=inputs,
        assumptions=dict(nand_annual_conversion_rates=[.20,.25,.30],hdd_annual_conversion_rates=[.15,.20,.25],
          central_nand_intensity=1.8,central_hdd_tb=45, nearline_2030_average_units_m=u1,legacy_2030_eb=legacy,
          interpretation='Migration of surviving 2026 throughput into a higher-intensity cohort at least once; not installed-fleet replacement, HAMR share, or repeated compounding of node gains.',
          caveats=['Historical bit/unit adoption is not observed wafer or original-line conversion.',
                   'Net throughput growth remains unverified and is held at 2030 annual-average levels.',
                   'Endpoint density applies once to converted and additional throughput; yield/QLC not added again.',
                   'Migration paths do not establish annual density, net-throughput or supply paths.',
                   'Low/high corners are sensitivities, not confidence intervals or probabilities.']),
        demand_cases_2030_eb=old['demand_cases_2030_eb'],conversion_paths=paths,supply_scenarios=rows,
        balances=balances,central=central,bounds=bounds,supply_shares=shares,
        retained_fixed_conversion_sensitivities=old['supply_sensitivities'],
        required_2030_average_conversion=old['conversion_requirements'],
        tests='PASS: frozen source; 24 paths, 18 supply cases, 72 balances; cohort identities, stress reproduction, average/exit separation, exact independent central checks')

def csv_text(rows):
    buf=io.StringIO(newline=''); w=csv.DictWriter(buf,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows);return buf.getvalue()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if not a.output.is_absolute():p.error('Absolute output path required')
    z=build(); outputs={'model-results.json':json.dumps(z,indent=2)+'\n',
      'annual-conversion-paths.csv':csv_text(z['conversion_paths']),
      'supply-scenarios.csv':csv_text(z['supply_scenarios']),
      '2030-balance.csv':csv_text(z['balances'])}
    if any((a.output/n).exists() for n in outputs):p.error('Refusing to overwrite historical outputs')
    a.output.mkdir(parents=True,exist_ok=True)
    for n,body in outputs.items():
        with (a.output/n).open('x') as f:f.write(body)
    print(json.dumps({k:z[k] for k in ['tests','central','bounds','supply_shares']},indent=2))

if __name__=='__main__':main()
