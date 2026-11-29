"""Read-only checks: frozen HTTP exports versus current source and aggregation."""
import json
from pathlib import Path
import httpx
import os

def main():
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-trends';demo=json.loads((root/'demo.json').read_text(encoding='utf-8'))
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=30) as c:
        for filename,ref in [('hiv-trend',demo['hiv']['report']),('covid-before',demo['covid']['frozen_before']),('covid-after',demo['covid']['frozen_after'])]:
            saved=json.loads((root/(filename+'.json')).read_text(encoding='utf-8'));response=c.get(ref['json_url']);response.raise_for_status();assert response.json()==saved
            assert saved['id']==ref['id'] and saved['version']==ref['version']
        old=json.loads((root/'covid-before.json').read_text(encoding='utf-8'))['aggregation'];after=json.loads((root/'covid-after.json').read_text(encoding='utf-8'))['aggregation']
        latest=c.post('/ivd/trends/aggregate',json=demo['covid']['query']);latest.raise_for_status();latest=latest.json()
        assert old['rate_per_1000'] is None and old['shipment_quantity'] is None
        assert after['rate_per_1000']==1 and after['shipment_quantity']==1000 and after['shipments'][0]['version']==2
        assert latest['rate_per_1000']==2 and latest['incident_count']==2
        hiv=json.loads((root/'hiv-trend.json').read_text(encoding='utf-8'));assert hiv['aggregation']['raw_receipts']==7 and hiv['aggregation']['incident_count']==6
        assert hiv['aggregation']['incident_lot_count']==2 and hiv['aggregation']['rate_per_1000']==6
        assert any(s['review'] and s['review']['capa_id']==demo['hiv']['capa_id'] for s in hiv['signals'])
        for complaint in hiv['aggregation']['complaints']:
            response=c.get('/ivd/complaints/'+complaint['id']);response.raise_for_status();assert response.json()['lot']['id']==complaint['lot_id']
        checks={'frozen_exports_equal_persisted_reports':True,'source_case_and_lot_traceable':True,'hiv_rate_per_1000':6,'hiv_repeat_lots':2,'capa_link_preserved':True,'covid_frozen_missing_quantity':True,'covid_frozen_after_correction_rate':1,'covid_latest_after_reclassification_rate':2}
        (root/'artifact-checks.json').write_bytes(json.dumps(checks,ensure_ascii=False,indent=2).encode('utf-8'));print(json.dumps(checks,ensure_ascii=False))
if __name__=='__main__':main()
