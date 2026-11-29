"""Separate format, document coverage and reference validity. Does not score semantic truth."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.ivd_impact_reviews import validate_draft,PROMPT_VERSION
from backend.impact_validation import evaluate
if __name__=='__main__':
    root=Path('reports/impact-reviews');snapshot=json.loads((root/'review-snapshot.json').read_text(encoding='utf-8'));ids=json.loads((root/'id-map.json').read_text(encoding='utf-8'));result=evaluate(snapshot,ids);(root/'evaluation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result['metrics'],ensure_ascii=False,indent=2))
