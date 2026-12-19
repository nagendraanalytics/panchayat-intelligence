from app.rules.engine import anchor_interpolate

def test_anchor_interpolation():
    anchors = [(25,0),(50,40),(70,60),(90,80),(95,100)]
    assert anchor_interpolate(25, anchors) == 0
    assert anchor_interpolate(50, anchors) == 40
    assert anchor_interpolate(60, anchors) == 50
    assert anchor_interpolate(95, anchors) == 100