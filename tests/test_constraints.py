from railway.constraints import evaluate_schedule

def test_metrics_have_expected_fields():
    result = evaluate_schedule([0, 0, 0, 0, 0])
    assert {"cost","delay","waiting","conflicts","completion"} <= result.keys()
    assert result["conflicts"] >= 0
