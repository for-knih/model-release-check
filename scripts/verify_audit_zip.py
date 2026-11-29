"""Verify hashes without extracting ZIP paths. Exit 0 match, 1 mismatch, 2 I/O error."""
import argparse,json,sys,hashlib,secrets
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.audit_zip import verify,MAX_BYTES

def main():
    p=argparse.ArgumentParser();p.add_argument('zip_path');p.add_argument('--manifest',help='Trusted manifest exported separately');p.add_argument('--json-output');p.add_argument('--sha256-file',help='Separately stored trusted archive SHA-256');args=p.parse_args()
    try:
        path=Path(args.zip_path)
        if path.stat().st_size>MAX_BYTES:raise ValueError('ZIP 크기 제한 초과')
        expected=json.loads(Path(args.manifest).read_text(encoding='utf-8-sig')) if args.manifest else None
        result=verify(path.read_bytes(),expected)
        if args.sha256_file:
            baseline=Path(args.sha256_file).read_text(encoding='utf-8-sig').strip().split()[0]
            matched=secrets.compare_digest(hashlib.sha256(path.read_bytes()).hexdigest(),baseline.lower())
            result['trusted_archive_hash_matches']=matched
            result['matches']=result['matches'] and matched
    except (OSError,ValueError) as e:print(str(e),file=sys.stderr);return 2
    text=json.dumps(result,ensure_ascii=False,indent=2);print(text)
    if args.json_output:Path(args.json_output).write_text(text,encoding='utf-8')
    return 0 if result['matches'] else 1
if __name__=='__main__':raise SystemExit(main())
