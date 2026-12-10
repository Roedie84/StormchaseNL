"""0.66.0: hoog water en overstroming (Rijkswaterstaat) tellen niet mee.
Ruud 10-12: "Hoogwater meldingen uit, slaat nergens op"."""
from datetime import datetime, timezone

import meteoalarm_json as M
from taal import is_waterwaarschuwing

NU = datetime(2026, 12, 10, 13, 0, tzinfo=timezone.utc)


def _melding(event, soort, ident):
    info = {
        "language": "nl-NL", "area": [{"areaDesc": "Gelderland"}], "certainty": "Likely",
        "event": event, "expires": "2026-12-10T14:59:59+00:00",
        "headline": "Waarschuwingen voor Gelderland - Nederland",
        "onset": "2026-12-10T12:40:00+00:00",
        "parameter": [{"value": "2; yellow; Moderate", "valueName": "awareness_level"},
                      {"value": soort, "valueName": "awareness_type"}],
        "severity": "Moderate", "urgency": "Future",
    }
    return {"alert": {"identifier": ident, "msgType": "Update", "info": [info]}}


def test_waterwaarschuwingen_vallen_weg_wind_blijft():
    data = {"warnings": [
        _melding("awareness_type=07,awareness_level=2.0", "7; coastalevent", "a"),
        _melding("awareness_type=12,awareness_level=2.0", "12; flooding", "b"),
        _melding("Moderate wind", "1; Wind", "c"),
    ]}
    uit = M.waarschuwingen(data, NU)
    assert [w["soort"] for w in uit] == ["wind"]


def test_regen_met_wateroverlast_blijft_staan():
    assert not is_waterwaarschuwing("13; rain-flood")
    assert not is_waterwaarschuwing("heavy rain")
    assert is_waterwaarschuwing("awareness_type=07,awareness_level=2.0")
    assert is_waterwaarschuwing("Coastal event")
    assert is_waterwaarschuwing("flooding")
    assert not is_waterwaarschuwing(None)
