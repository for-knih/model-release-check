"""Pure, tool-free mock predictor. stdin has scoped synthetic data; DB URL is empty."""
import sys,json,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pydantic import ValidationError
from backend import ai_versions as versions,qa_feedback as qa,ivd_impact_reviews as impact
from backend.specs import fingerprint

def predict(payload):
    start=time.perf_counter();snap=payload['input'];settings=payload['settings'];config=settings['config'];raw=versions.mock_response(snap,config)
    try:
        parsed=qa.Prediction.model_validate(raw);projected={'items':[item.model_dump(exclude={'impact_item_ids'}) for item in parsed.items]};checked=impact.validate_draft(snap,projected)
        return {'result':{**checked,'impact_item_ids':sorted({id for item in parsed.items for id in item.impact_item_ids}),'processing_ms':(time.perf_counter()-start)*1000,'used_setting_version_id':settings['version_id'],'model_id':config['model_id'],'prompt_version':config['prompt_revision'],'response_schema_version':config['response_schema_version'],'input_snapshot_digest':fingerprint(snap),'method':'mock'},'error':None}
    except ValidationError:return {'result':None,'error':'response_schema_invalid'}
if __name__=='__main__':
    try:result=predict(json.load(sys.stdin))
    except Exception:result={'result':None,'error':'provider_error'}
    print(json.dumps(result,ensure_ascii=False))
