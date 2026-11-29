"""Read-only verification of exported demo evidence against the running API."""
import json
import os
from pathlib import Path
import httpx


def main():
    root = Path(os.getenv('IVD_DEMO_REPORT_ROOT', 'reports')) / 'ivd-reporting'
    demo = json.loads((root / 'demo.json').read_text(encoding='utf-8'))
    checks = {}
    with httpx.Client(base_url=os.getenv('IVD_API_URL', 'http://127.0.0.1:8000'), timeout=30) as client:
        for name in ['hiv-kr-internal', 'hiv-eu-internal', 'covid-unconfirmed', 'covid-initial-mock', 'covid-followup-draft']:
            saved = json.loads((root / (name + '.json')).read_text(encoding='utf-8'))
            response = client.get(f"/ivd/internal-reports/{saved['id']}/export?format=json")
            response.raise_for_status()
            assert response.json() == saved, name
            assert saved['snapshot']['watermark'] == '가상 제품 · 검토용 예시'
            checks[name + '_matches_stored_record'] = True
    initial = json.loads((root / 'covid-initial-mock.json').read_text(encoding='utf-8'))
    followup = json.loads((root / 'covid-followup-draft.json').read_text(encoding='utf-8'))
    assert initial['state'] == 'mock_submitted'
    assert initial['submission']['mock'] and not initial['submission']['external_transmission']
    assert followup['previous_report_id'] == initial['id']
    assert followup['snapshot']['comparison']['changed_sections']
    assert demo['hiv']['eu_unchanged_after_kr_revision']
    assert demo['covid']['submission_retry_same_record']
    assert demo['notifications']['second_created'] == 0
    assert demo['external_transmissions'] == 0
    checks.update(mock_submission_preserved=True, followup_links_previous_submission=True,
                  market_independence=True, alert_retry_created_zero=True, external_transmissions=0)
    (root / 'artifact-checks.json').write_text(json.dumps(checks, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(checks, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
