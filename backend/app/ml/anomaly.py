import numpy as np

def detect_anomaly(value: float, district_values: list[float]):
    if not district_values or len(district_values) < 5:
        return None
    arr = np.array(district_values, dtype=float)
    median = float(np.median(arr))
    mad = float(np.median(np.abs(arr - median)))
    if mad == 0:
        return None
    z = 0.6745 * (value - median) / mad
    if abs(z) > 3.5:
        return {
            "signal_type": "anomaly",
            "value": value,
            "confidence": min(abs(z) / 5.0, 1.0),
            "explanation": {"median": median, "mad": mad, "z": z},
        }
    return None