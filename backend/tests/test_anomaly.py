from app.ml.anomaly import detect_anomaly

def test_anomaly_detected():
    values = [50, 52, 51, 53, 52, 54, 51, 50, 52, 53]
    result = detect_anomaly(99, values)
    assert result is not None
    assert result["signal_type"] == "anomaly"

def test_no_anomaly():
    values = [50, 52, 51, 53, 52, 54, 51, 50, 52, 53]
    result = detect_anomaly(52, values)
    assert result is None