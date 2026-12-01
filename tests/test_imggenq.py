import pytest
import ai.imggenq as mod

CASES = [
    ("igq_cancel_propagate", (1,)),
    ("igq_state_terminal", (1,)),
    ("igq_result_by_request", (1,)),
    ("igq_submit_order", (1,)),
    ("igq_error_classify", (1,)),
    ("igq_quota_once", (1,)),
    ("load_imggenq", (1,)),
    ("build_imggenq", (1,)),
    ("render_imggenq", (1,)),
    ("validate_imggenq", (1,)),
    ("metrics_imggenq", (1,)),
    ("audit_imggenq", (1,)),
    ("fallback_imggenq", (1,)),
    ("determinism_imggenq", (1,)),
    ("replay_imggenq", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
