"""tests for the download queue error message filter"""

from download.src.queue_interact import PendingInteract

MEMBERS_PHRASE = "available to this channel's members"


def _capture_update(monkeypatch, **kwargs):
    captured = {}

    def fake_update(self, must_list, must_not_list, source):
        captured["must"] = must_list
        captured["must_not"] = must_not_list
        captured["source"] = source

    monkeypatch.setattr(PendingInteract, "_update_by_query", fake_update)
    PendingInteract(status="pending").update_bulk(
        channel_id=None, vid_type=None, new_status="ignore", **kwargs
    )
    return captured


def _capture_delete(monkeypatch, **kwargs):
    captured = {}

    def fake_delete(self, must_list):
        captured["must"] = must_list

    monkeypatch.setattr(PendingInteract, "_delete_by_query", fake_delete)
    PendingInteract(status="pending").delete_bulk(
        channel_id=None, vid_type=None, **kwargs
    )
    return captured


def test_update_bulk_filters_on_error_text(monkeypatch):
    captured = _capture_update(monkeypatch, error_text=MEMBERS_PHRASE)

    assert {"match_phrase": {"message": MEMBERS_PHRASE}} in captured["must"]


def test_update_bulk_without_error_text_has_no_phrase_clause(monkeypatch):
    captured = _capture_update(monkeypatch)

    assert not any("match_phrase" in clause for clause in captured["must"])


def test_delete_bulk_filters_on_error_text(monkeypatch):
    captured = _capture_delete(monkeypatch, error_text=MEMBERS_PHRASE)

    assert {"match_phrase": {"message": MEMBERS_PHRASE}} in captured["must"]


def test_delete_bulk_filters_on_error_state(monkeypatch):
    captured = _capture_delete(monkeypatch, error=True)

    assert {"exists": {"field": "message"}} in captured["must"]

    captured = _capture_delete(monkeypatch, error=False)

    assert {"bool": {"must_not": [{"exists": {"field": "message"}}]}} in (
        captured["must"]
    )
