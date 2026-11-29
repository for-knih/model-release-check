"""Local SQLite synthetic-data backup/restore; never touches a production DB."""
import argparse,hashlib,json,sqlite3
from pathlib import Path

def restore_check(source,backup,restored):
    paths=[Path(x).resolve() for x in (source,backup,restored)]
    if len(set(paths))!=3:raise ValueError('Source, backup and restored DB must differ')
    if not paths[0].is_file():raise ValueError('Source DB missing')
    if paths[1].exists() or paths[2].exists():raise ValueError('Refusing to overwrite backup/restore')
    for p in paths[1:]:p.parent.mkdir(parents=True,exist_ok=True)
    def copy(a,b):
        with sqlite3.connect(a) as src,sqlite3.connect(b) as dst:src.backup(dst)
    copy(paths[0],paths[1]);copy(paths[1],paths[2])
    def inventory(path):
        with sqlite3.connect(path) as c:
            check=c.execute('PRAGMA integrity_check').fetchone()[0]
            fk=c.execute('PRAGMA foreign_key_check').fetchall()
            tables=[r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
            counts={};hashes={}
            for table in tables:
                rows=c.execute('SELECT * FROM "'+table.replace('"','""')+'"').fetchall();counts[table]=len(rows)
                hashes[table]=hashlib.sha256(json.dumps(sorted(rows,key=repr),ensure_ascii=False,default=str).encode()).hexdigest()
            links=[]
            for target,rev in c.execute("SELECT target,revision FROM security_events WHERE action='business_write'"):
                if target.startswith('ivd_documents:'):
                    id=target.split(':',1)[1];row=c.execute('SELECT revision FROM ivd_documents WHERE id=?',(id,)).fetchone();links.append(bool(row and str(row[0])==rev))
            return {'integrity':check,'foreign_key_errors':fk,'counts':counts,'table_hashes':hashes,'document_audit_links':links}
    before=inventory(paths[0]);after=inventory(paths[2]);return {'source':str(paths[0]),'backup':str(paths[1]),'restored':str(paths[2]),'matches':before==after,'restored_inventory':after,'fictional':'가상 제품 · 검토용 예시'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('backup');p.add_argument('restored');p.add_argument('--output');a=p.parse_args();r=restore_check(a.source,a.backup,a.restored);text=json.dumps(r,ensure_ascii=False,indent=2)
    if a.output:Path(a.output).write_text(text,encoding='utf-8')
    print(text);raise SystemExit(0 if r['matches'] else 1)
