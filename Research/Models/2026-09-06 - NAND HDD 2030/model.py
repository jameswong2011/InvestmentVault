#!/usr/bin/env python3
"""NAND/HDD 2026-2030 scenario model. Decimal EB; standard library only.

All forward driver paths are analyst assumptions, not vendor forecasts.
Run with an ABSOLUTE output directory; refuses to overwrite existing outputs.
See the accompanying macro note for source dates, scope and limitations.
"""
import argparse, copy, csv, json, math
from pathlib import Path

YEARS = list(range(2026, 2031))
PARAMS = {
    'nand_2026_supply_eb': 1200.0, 'nand_2026_sufficiency': -0.045,
    'nand_demand_cagr': 0.19, 'nand_array_wpm_2026': 1270000.0,
    'wafer_growth': [0.02, 0.04, 0.06, 0.07],
    'density_growth_ex_logical_mix': [0.16, 0.15, 0.15, 0.13],
    'logical_mix_growth': [0.015, 0.02, 0.015, 0.01],
    'yield_factors': [1.0, 1.0, 1.0, 1.0],
    'nand_raw_to_host': 1.08,
    'hdd_nearline_2026_eb': 1900.0, 'hdd_legacy_2026_eb': 150.0,
    'hdd_nearline_units_2026_m': 90.0, 'hdd_nearline_units_growth': 0.02,
    'hdd_average_tb_growth': 0.18, 'hdd_legacy_bit_growth': -0.10,
    'hdd_demand_cagr': 0.20, 'embedded_media_nand_2030_eb': 50.0,
}

CENTRAL = {
    'video_users_bn': [.08, .20, .40, .65, .90],
    'video_min_day': [1, 2, 4, 6, 8], 'video_mbps': [10, 10, 10, 11, 12],
    'image_users_bn': [.2, .35, .55, .75, 1],
    'images_day': [3, 5, 7, 8, 10], 'image_mb': 3.0,
    'audio_users_bn': [.1, .15, .2, .3, .4],
    'audio_min_day': [2, 3, 4, 5, 6], 'audio_kbps': 128.0,
    'retained_fraction': .65, 'derivative_multiplier': 1.8,
    'net_new_fraction': .75, 'physical_protection': 1.5,
    'occupancy': .8, 'persistent_flash_share': .2,
    'annual_corpus_deletion': .05, 'hot_days': 7.0,
    'nand_replacement_hazard': .02, 'hdd_replacement_hazard': .02,
    'activity_scale': 1.0,
}
MASS = copy.deepcopy(CENTRAL)
MASS.update(video_users_bn=[.08,.25,.6,1.2,2], video_min_day=[1,2.5,4,6,10],
    video_mbps=[10,10,11,12,12], image_users_bn=[.2,.4,.8,1.3,2],
    images_day=[3,5,8,10,12], audio_users_bn=[.1,.2,.4,.6,.8],
    audio_min_day=[2,3,5,7,10], retained_fraction=.7,
    net_new_fraction=.8, persistent_flash_share=.25, annual_corpus_deletion=.03)
EPHEMERAL = copy.deepcopy(CENTRAL)
EPHEMERAL.update(video_users_bn=[.08,.12,.2,.3,.4], video_min_day=[1,1.5,2,2.5,3],
    video_mbps=[10]*5, retained_fraction=.3, derivative_multiplier=1.5,
    net_new_fraction=.5, persistent_flash_share=.1, annual_corpus_deletion=.2, hot_days=3)
FOREVER_MIXED = copy.deepcopy(CENTRAL)
FOREVER_MIXED.update(retained_fraction=1.0, annual_corpus_deletion=0.0)
FOREVER_FLASH = copy.deepcopy(FOREVER_MIXED)
FOREVER_FLASH.update(persistent_flash_share=1.0)

def video_eb(users_bn, mins, mbps):
    return users_bn * mins * mbps * 2.7375

def media(p):
    rows, corpus, prior_n, prior_h = [], 0.0, 0.0, 0.0
    assert 0 < p['occupancy'] <= 1
    for k in ['retained_fraction','net_new_fraction','persistent_flash_share',
              'annual_corpus_deletion','nand_replacement_hazard','hdd_replacement_hazard']:
        assert 0 <= p[k] <= 1, k
    for i, year in enumerate(YEARS):
        video = video_eb(p['video_users_bn'][i], p['video_min_day'][i], p['video_mbps'][i])
        images = p['image_users_bn'][i] * p['images_day'][i] * p['image_mb'] * .365
        audio = video_eb(p['audio_users_bn'][i], p['audio_min_day'][i], p['audio_kbps']/1000)
        video, images, audio = [x*p['activity_scale'] for x in [video, images, audio]]
        gross = video + images + audio
        logical_add = gross*p['retained_fraction']*p['derivative_multiplier']*p['net_new_fraction']
        corpus = corpus*(1-p['annual_corpus_deletion']) + logical_add
        protected = corpus*p['physical_protection']/p['occupancy']
        persistent_n = protected*p['persistent_flash_share']*PARAMS['nand_raw_to_host']
        persistent_h = protected*(1-p['persistent_flash_share'])
        # Only material not already covered by the persistent flash copy gets a
        # processing/working-set copy here. No separate CDN multiplier is added.
        hot_n = (gross*p['derivative_multiplier']*p['net_new_fraction']
            *(1-p['retained_fraction']*p['persistent_flash_share'])
            *p['physical_protection']/p['occupancy']*PARAMS['nand_raw_to_host']*p['hot_days']/365)
        nstock = persistent_n + hot_n
        npurchase = max(0., nstock - prior_n*(1-p['nand_replacement_hazard']))
        hpurchase = max(0., persistent_h - prior_h*(1-p['hdd_replacement_hazard']))
        # Retain surplus installed capacity after a corpus contraction. A later
        # rebound must reuse it rather than buying previously provisioned space.
        installed_n = prior_n*(1-p['nand_replacement_hazard']) + npurchase
        installed_h = prior_h*(1-p['hdd_replacement_hazard']) + hpurchase
        rows.append(dict(year=year, gross_video_eb=video, gross_image_eb=images,
            gross_audio_eb=audio, gross_media_eb=gross, logical_add_eb=logical_add,
            logical_corpus_eb=corpus, persistent_nand_raw_eb=persistent_n,
            hot_nand_raw_eb=hot_n, total_nand_raw_stock_eb=nstock,
            hdd_stock_eb=persistent_h, installed_nand_raw_capacity_eb=installed_n,
            installed_hdd_capacity_eb=installed_h, nand_raw_purchases_eb=npurchase,
            hdd_purchases_eb=hpurchase))
        prior_n, prior_h = installed_n, installed_h
    return rows

def run():
    central = media(CENTRAL)
    embedded = copy.deepcopy(CENTRAL)
    embedded['activity_scale'] = PARAMS['embedded_media_nand_2030_eb']/central[-1]['nand_raw_purchases_eb']
    scenarios = {'embedded_allowance': embedded, 'ephemeral': EPHEMERAL,
        'central': CENTRAL, 'mass_adoption': MASS, 'forever_mixed': FOREVER_MIXED,
        'forever_all_flash': FOREVER_FLASH}
    results = {k:media(v) for k,v in scenarios.items()}
    s, wpm, density, logical_mix = PARAMS['nand_2026_supply_eb'], PARAMS['nand_array_wpm_2026'], 1., 1.
    market = []
    for i, year in enumerate(YEARS):
        if i:
            j=i-1
            wpm *= 1+PARAMS['wafer_growth'][j]
            density *= (1+PARAMS['density_growth_ex_logical_mix'][j])*PARAMS['yield_factors'][j]
            logical_mix *= 1+PARAMS['logical_mix_growth'][j]
            s=PARAMS['nand_2026_supply_eb']*(wpm/PARAMS['nand_array_wpm_2026'])*density*logical_mix
        d=PARAMS['nand_2026_supply_eb']/(1+PARAMS['nand_2026_sufficiency'])*(1+PARAMS['nand_demand_cagr'])**i
        units=PARAMS['hdd_nearline_units_2026_m']*(1+PARAMS['hdd_nearline_units_growth'])**i
        tb=(PARAMS['hdd_nearline_2026_eb']/PARAMS['hdd_nearline_units_2026_m'])*(1+PARAMS['hdd_average_tb_growth'])**i
        nearline=units*tb
        legacy=PARAMS['hdd_legacy_2026_eb']*(1+PARAMS['hdd_legacy_bit_growth'])**i
        hs=nearline+legacy
        hd=(PARAMS['hdd_nearline_2026_eb']+PARAMS['hdd_legacy_2026_eb'])*(1+PARAMS['hdd_demand_cagr'])**i
        row=dict(year=year, nand_array_wpm=wpm, density_index=density, logical_mix_index=logical_mix,
            nand_good_tb_per_array_wafer=s*1e6/(wpm*12), nand_supply_raw_eb=s,
            nand_supply_fixed_wafers_eb=PARAMS['nand_2026_supply_eb']*density*logical_mix,
            nand_demand_base_raw_eb=d, nand_base_sufficiency_pct=100*(s/d-1),
            hdd_nearline_units_m=units, hdd_nearline_average_tb=tb, hdd_nearline_eb=nearline,
            hdd_legacy_eb=legacy, hdd_supply_eb=hs, hdd_demand_base_eb=hd,
            hdd_base_sufficiency_pct=100*(hs/hd-1),
            combined_nominal_supply_eb=s+hs,
            flash_share_nominal_supply_pct=100*s/(s+hs),
            flash_share_host_supply_pct=100*(s/PARAMS['nand_raw_to_host'])/(s/PARAMS['nand_raw_to_host']+hs))
        for name, values in results.items():
            dn=values[i]['nand_raw_purchases_eb']-results['embedded_allowance'][i]['nand_raw_purchases_eb']
            dh=values[i]['hdd_purchases_eb']-results['embedded_allowance'][i]['hdd_purchases_eb']
            row[name+'_nand_incremental_eb']=dn
            row[name+'_nand_total_demand_eb']=d+dn
            row[name+'_nand_sufficiency_pct']=100*(s/(d+dn)-1)
            row[name+'_hdd_incremental_eb']=dh
            row[name+'_hdd_total_demand_eb']=hd+dh
            row[name+'_hdd_sufficiency_pct']=100*(hs/(hd+dh)-1)
        market.append(row)
    return market, scenarios, results

def tests(market, scenarios, results):
    assert math.isclose(video_eb(1,10,10),273.75)
    assert math.isclose(market[0]['nand_base_sufficiency_pct'],100*PARAMS['nand_2026_sufficiency'])
    assert math.isclose(results['embedded_allowance'][-1]['nand_raw_purchases_eb'],PARAMS['embedded_media_nand_2030_eb'])
    assert all(r['hot_nand_raw_eb']==0 and r['hdd_stock_eb']==0 for r in results['forever_all_flash'])
    p=copy.deepcopy(CENTRAL)
    p.update(retained_fraction=0.,nand_replacement_hazard=0.,hdd_replacement_hazard=0.,
        video_users_bn=[1.]*5,video_min_day=[1.]*5,video_mbps=[10.]*5,
        image_users_bn=[0.]*5,audio_users_bn=[0.]*5)
    constant=media(p)
    assert all(abs(r['nand_raw_purchases_eb'])<1e-9 for r in constant[1:]), 'Do not rebuy cache each turn'
    assert all(r['hdd_purchases_eb']==0 for r in constant)
    p['video_users_bn']=[1.,.5,1.,1.,1.]
    shrink_rebound=media(p)
    assert all(abs(r['nand_raw_purchases_eb'])<1e-9 for r in shrink_rebound[1:]), 'Reuse excess capacity after contraction'
    for rows in results.values():
        for r in rows:
            assert math.isclose(r['gross_media_eb'],sum(r[k] for k in ['gross_video_eb','gross_image_eb','gross_audio_eb']))
            assert all(math.isfinite(v) and v>=0 for v in r.values())
    assert all(math.isclose(r['combined_nominal_supply_eb'], r['nand_supply_raw_eb']+r['hdd_supply_eb']) for r in market)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', required=True, type=Path)
    args=ap.parse_args()
    if not args.output.is_absolute():
        ap.error('--output must be an absolute directory')
    market, scenarios, results = run()
    tests(market,scenarios,results)
    args.output.mkdir(parents=True,exist_ok=True)
    payload={'parameters':PARAMS,'scenarios':scenarios,'market':market,'media':results}
    files={'model-results.json':json.dumps(payload,indent=2)+'\n'}
    for filename, rows in [('annual-balance.csv',market),('media-cohorts.csv',[
        dict(scenario=name,**r) for name,rr in results.items() for r in rr])]:
        import io
        stream=io.StringIO(newline='')
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
        files[filename]=stream.getvalue()
    for name in files:
        if (args.output/name).exists():
            ap.error('Refusing to overwrite '+str(args.output/name))
    for name, content in files.items():
        (args.output/name).write_text(content)
    print('Unit/accounting tests passed; wrote '+', '.join(files))
    print(json.dumps({'2030_market':market[-1],'2030_media':{k:v[-1] for k,v in results.items()},
        'embedded_activity_scale':scenarios['embedded_allowance']['activity_scale']},indent=2))

if __name__ == '__main__':
    main()
