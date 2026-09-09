#!/usr/bin/env python3
"""Physical additions -> annual EB; conditional run-rates, not a global forecast.

Uses the frozen opening calibration and demand assumptions, not its supply path.
WPM inputs are reported project phases; no company-confirmed net NAND census.
Disk capacity is Resonac's announced company-wide increment, not world HDD units.
"""
from pathlib import Path
import csv
import hashlib
import json
import math

VAULT = Path('/Users/alexcohen/InvestmentVault')
OUT = Path(__file__).resolve().parent
BASE = VAULT / 'Research/Models/2026-09-06 - NAND HDD 2030/model-results.json'
BASE_SHA256 = '12fadb2a358a16adc03a8e122cb46cfde3970a72a81847c06a4cb23189e4ef6c'
SOURCES = {
    'ymtc_report': 'https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690',
    'dalian_equipment_report': 'https://zdnet.co.kr/view/?no=20260824150803',
    'dalian_design_report': 'https://www.tomshardware.com/pc-components/ssds/sk-hynix-to-expand-production-capacity-in-china-as-it-mulls-solidigm-ipo-report-claims-second-phase-of-fab-could-boost-local-production-by-50-percent',
    'resonac_company_release': 'https://uk.marketscreener.com/news/resonac-expanding-hard-disk-media-production-capacity-in-response-to-growing-storage-demand-towar-ce7f5bd8dd8af220',
    'seagate_density_example': 'https://investors.seagate.com/news/news-details/2026/Seagate-Delivers-Industrys-Highest-Capacity-Hard-Drives-with-Next-Generation-Mozaic-4/default.aspx',
    'toshiba_content_example': 'https://www.toshiba-storage.com/wp/wp-content/uploads/2026/03/TOSHIBA_Article-Storage-Trends-2026.pdf',
}


def close(a, b):
    assert math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), (a, b)


def build():
    raw = BASE.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == BASE_SHA256
    market = json.loads(raw)['market']
    a, z = market[0], market[-1]
    n0, w0 = a['nand_supply_raw_eb'], a['nand_array_wpm']
    tbw = a['nand_good_tb_per_array_wafer']
    h0, u0, u1 = a['hdd_supply_eb'], a['hdd_nearline_units_m'], z['hdd_nearline_units_m']
    t0, legacy0, legacy1 = a['hdd_nearline_average_tb'], a['hdd_legacy_eb'], z['hdd_legacy_eb']
    target_wpm = w0 * .20
    p0, disk0_m, added_disks_m = 10., 160., 50.
    tb_disk0 = t0 / p0  # Analyst proxy, NOT Resonac's observed customer mix.
    def nand(wpm, d=1., realise=1.):
        return wpm * 12 * tbw * d * realise / 1e6

    phases = [
        ('Dalian initial equipment programme', 30000, 30000, 'H1 2027 equipment target; ramp not a full-year shipment forecast'),
        ('YMTC third fab 2027 milestone', 50000, 50000, '50k WPM by 2027; NAND share not specified'),
        ('Nearest quantified phases combined', 80000, 80000, '30k Dalian plus 50k YMTC; alternatives below are not additive'),
        ('Dalian full design plus YMTC 50k milestone', 100000, 100000, 'Dalian 50k replaces its 30k phase; mature date unresolved'),
        ('YMTC third fab full design plus Dalian', 130000, 150000, 'YMTC 100k plus Dalian 30-50k; full-rate date unresolved'),
        ('All three planned new YMTC fabs plus Dalian', 330000, 350000, 'Undated outer case, NOT committed 2030 capacity'),
        ('Assumed 20 percent net wafer addition', target_wpm, target_wpm, 'Analyst aggregate target, NOT disclosed project capacity'),
    ]
    nrows = []
    for name, low, high, timing in phases:
        nrows.append(dict(case=name, wpm_low=low, wpm_high=high,
            wafer_growth_low_pct=low/w0*100, wafer_growth_high_pct=high/w0*100,
            annual_eb_at_starting_density_low=nand(low), annual_eb_at_starting_density_high=nand(high),
            annual_eb_low=nand(low, 1.6), annual_eb_high=nand(high, 2.),
            global_output_equivalent_low_pct=nand(low, 1.6)/n0*100,
            global_output_equivalent_high_pct=nand(high, 2.)/n0*100,
            residual_to_20pct_target_low_wpm=target_wpm-high,
            residual_to_20pct_target_high_wpm=target_wpm-low, timing=timing))

    disk_rows = []
    for tb in (tb_disk0, 3., 40./12., 4., 5.):
        disk_rows.append(dict(tb_per_physical_disk_both_sides=tb,
            added_disks_m_per_year=added_disks_m,
            annual_eb=added_disks_m*tb,
            global_2026_hdd_output_equivalent_pct=added_disks_m*tb/h0*100,
            quantity_effect_at_starting_density_eb=added_disks_m*tb_disk0,
            density_premium_on_added_disks_eb=added_disks_m*(tb-tb_disk0),
            annual_eb_at_80pct_realisation=added_disks_m*tb*.8))

    content = []
    old_units_m = disk0_m/p0
    for name, p_existing, p_added in (
        ('Ten platters throughout', 10., 10.),
        ('Existing stays ten; incremental drives use twelve', 10., 12.),
        ('All covered production moves from ten to twelve', 12., 12.),
    ):
        existing_content = old_units_m*(p_existing-p0)
        disks_for_extra_units = added_disks_m-existing_content
        extra_units = disks_for_extra_units/p_added
        content.append(dict(case=name, starting_covered_units_m=old_units_m,
            extra_disks_for_existing_units_m=existing_content,
            disks_for_extra_units_m=disks_for_extra_units,
            incremental_units_m=extra_units, ending_units_m=old_units_m+extra_units,
            unit_growth_pct=extra_units/old_units_m*100))

    unit_bridge = []
    for r, p_converted, p_new in ((0.,10.,10.),(.05,12.,12.),(.10,12.,12.),(.50,12.,12.)):
        need_existing = u0*r*(p_converted-p0)
        need_new = (u1-u0)*p_new
        need_total = need_existing+need_new
        unit_bridge.append(dict(converted_starting_drive_fraction=r,
            starting_platters=p0, converted_platters=p_converted, new_drive_platters=p_new,
            additional_units_m=u1-u0, disks_for_incremental_units_m=need_new,
            additional_disks_for_existing_units_m=need_existing,
            total_extra_disks_required_m=need_total,
            resonac_arithmetic_coverage_pct=added_disks_m/need_total*100,
            further_extra_disks_required_m=need_total-added_disks_m))

    dn = a['nand_demand_base_raw_eb']*(.5*1.2**4+.5*1.05**4)
    dh = 1900*1.15**4+legacy0*.9**4
    demand_bridge = []
    for medium, base_output, demand, contraction, low, high in (
        ('NAND',n0,dn,0.,nand(80000,1.6),nand(80000,2.)),
        ('HDD',h0,dh,legacy0-legacy1,added_disks_m*3.,added_disks_m*5.),
    ):
        gross_need = demand-base_output+contraction
        demand_bridge.append(dict(medium=medium, opening_total_output_eb=base_output,
            moderated_2030_demand_eb=demand, net_output_increase_needed_eb=demand-base_output,
            assumed_legacy_decline_to_offset_eb=contraction,
            output_increase_needed_in_growing_pool_eb=gross_need,
            quantified_project_contribution_low_eb=low, quantified_project_contribution_high_eb=high,
            contribution_coverage_low_pct=low/gross_need*100, contribution_coverage_high_pct=high/gross_need*100,
            residual_for_conversion_and_other_projects_low_eb=gross_need-high,
            residual_for_conversion_and_other_projects_high_eb=gross_need-low))

    cohort_subtotals = []
    for wpm in (80000.,100000.):
        for r in (.05,.10,.50):
            for d in (1.6,2.):
                added, conversion = nand(wpm,d), n0*r*(d-1)
                supply = n0+added+conversion
                cohort_subtotals.append(dict(reported_phase_wpm=wpm, converted_fraction=r,
                    new_density_multiple=d, new_wafer_contribution_eb=added,
                    existing_conversion_increment_eb=conversion, subtotal_annual_eb=supply,
                    output_growth_pct=(supply/n0-1)*100,
                    residual_to_moderated_demand_eb=dn-supply))

    close(nand(w0),n0)
    close(nand(80000,1.6),nand(80000)+nand(80000)*.6)
    for row in disk_rows:
        close(row['annual_eb'],row['quantity_effect_at_starting_density_eb']+row['density_premium_on_added_disks_eb'])
    for row in content:
        close(row['extra_disks_for_existing_units_m']+row['disks_for_extra_units_m'],added_disks_m)
    close(content[-1]['incremental_units_m'],1.5)
    close(content[-1]['extra_disks_for_existing_units_m'],32.)
    close(content[1]['incremental_units_m'],50/12)
    close(unit_bridge[0]['total_extra_disks_required_m'],74.188944)

    return dict(as_of='2026-09-07', inputs=dict(nand_2026_output_eb=n0,
        array_equivalent_wpm=w0, good_tb_per_array_wafer=tbw,
        additional_cohort_density_range=[1.6,2.], hdd_2026_output_eb=h0,
        nearline_2026_units_m=u0, nearline_2030_units_m=u1,
        nearline_2026_tb_per_drive=t0, assumed_starting_platters=p0,
        illustrative_starting_tb_per_disk=tb_disk0,
        resonac_starting_disks_m=disk0_m, resonac_target_disks_m=disk0_m+added_disks_m),
        limitations=[
            'All project EB are full-year-equivalent run-rates, not dated shipment guidance.',
            'NAND nominal calculation assumes all quoted WPM are comparable array wafers allocated to NAND, incremental to the base, with mature model good-output productivity.',
            'Reported YMTC plans allocate some capacity to DRAM; the allocation fraction and qualified output are not disclosed.',
            'Resonac +50m is its announced group capacity increase versus current capacity; moved idle tools are included once, not another addition.',
            'Resonac density, yields, product mix and full-rate year are not disclosed; 3-5 TB per disk is an analyst sensitivity, not customer guidance.',
            'Supplier market-share displacement and other component bottlenecks can reduce global incremental finished-drive output.',
            'Unit bridge assumes ten starting platters; this is an illustrative global content proxy, not a measured disk census.',
            'No capacity addition inferred from dollars, floor area or an unknown site denominator.',
        ], sources=SOURCES, source_calibration_sha256=BASE_SHA256,
        nand_phases=nrows, hdd_disk_output=disk_rows, hdd_platter_allocation=content,
        hdd_unit_target_disk_requirements=unit_bridge, moderated_demand_bridge=demand_bridge,
        nand_quantified_project_plus_conversion=cohort_subtotals,
        nand_per_10000_wpm_eb={str(d):nand(10000,d) for d in (1.,1.6,2.)},
        nand_nearest_phases_80pct_realisation_eb=[nand(80000,1.6,.8),nand(80000,2.,.8)])


def main():
    result=build()
    (OUT/'model-results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    for key, filename in (
        ('nand_phases','nand-wafer-additions.csv'),
        ('hdd_disk_output','hdd-disk-additions.csv'),
        ('hdd_platter_allocation','hdd-platter-allocation.csv'),
        ('hdd_unit_target_disk_requirements','hdd-unit-capacity-bridge.csv'),
        ('moderated_demand_bridge','demand-capacity-bridge.csv'),
        ('nand_quantified_project_plus_conversion','nand-conversion-subtotals.csv'),
    ):
        rows=result[key]
        with (OUT/filename).open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]))
            writer.writeheader(); writer.writerows(rows)
    print(json.dumps({k:result[k] for k in ('nand_per_10000_wpm_eb','moderated_demand_bridge','hdd_unit_target_disk_requirements')},indent=2))


if __name__=='__main__':
    main()
