"""Bootstrap random synthetic local accounts. Secrets written only to an ignored file."""
import os,json,secrets,hashlib,argparse,sys
sys.path.insert(0,str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from pathlib import Path
from sqlalchemy import select
from backend.db import Session
from backend.security import Account,SecurityEvent,now
from uuid import uuid4

def main():
    p=argparse.ArgumentParser();p.add_argument('--synthetic-local',action='store_true',required=True);p.add_argument('--output',default='local-security.tokens.json');a=p.parse_args()
    if os.getenv('APP_ENV','local')!='local':raise SystemExit('Only APP_ENV=local is supported')
    path=Path(a.output)
    if path.exists():raise SystemExit('Refusing to replace existing credentials')
    tokens={};grants=[{'product_id':product,'market':market} for product in ['IVD-HIV-DEMO','IVD-COVID-DEMO'] for market in ['KR','EU']]
    with Session() as s:
        for role in ['author','qa','auditor','admin']:
            id='local-'+role
            if s.get(Account,id):raise SystemExit('Synthetic accounts already exist')
            token=secrets.token_urlsafe(32);tokens[id]=token;s.add(Account(id=id,token_hash=hashlib.sha256(token.encode()).hexdigest(),roles=[role],grants=grants,active=True));s.add(SecurityEvent(id=str(uuid4()),actor='local-bootstrap',occurred_at=now(),action='account_bootstrap',target=id,outcome='success',trace_id='local-bootstrap',revision=None))
        path.write_text(json.dumps({'warning':'가상 제품 · 검토용 예시 / local only','tokens':tokens},ensure_ascii=False,indent=2),encoding='utf-8');s.commit()
    print('Synthetic credentials saved to '+str(path.resolve())+'; never commit this file.')
if __name__=='__main__':main()
