import base64
import json
import re
import zlib

import biathlonresults as api
import biathlonresults.api


def test_fetch_api_key():
    key = biathlonresults.api.fetch_api_key()
    assert re.fullmatch(r"[0-9a-fA-F-]{36}", key)


def test_rejected_api_key_is_refreshed(monkeypatch):
    stale = "00000000-0000-0000-0000-000000000000"
    monkeypatch.setattr(biathlonresults.api, "_api_key", stale)
    res = api.events(1819, api.consts.LevelType.BMW_IBU_WC)
    assert len(res) == 10
    assert biathlonresults.api._api_key != stale


def test_seasons():
    res = api.seasons()
    assert res[-1] == {
        "SeasonId": "5758",
        "Description": "1957/1958",
        "SortOrder": 1,
        "IsCurrent": False,
        "IsCurrentResults": False,
        "IsCurrentScheduled": False,
    }


def test_organizers():
    res = api.organizers()
    assert isinstance(res, list)


def test_analytic_results():
    res = api.analytic_results(
        "BT2425SWRLCP01MXSR", api.consts.AnalysisType.TOTAL_COURSE_TIME
    )
    assert isinstance(res, dict)
    assert res["Results"][0]["Name"] == "NORWAY"


def test_cups():
    res = api.cups(1819)
    assert isinstance(res, list)
    assert len(res) == 37


def test_cup_results():
    res = api.cup_results("BT1819SWRLCP__SMTS")
    assert isinstance(res, dict)
    assert isinstance(res["Rows"], list)
    assert res["Rows"][0]["Name"] == "BOE Johannes Thingnes"


def test_athletes():
    res = api.athletes("boe", "johannes")
    assert isinstance(res, dict)
    assert isinstance(res["Athletes"], list)
    assert "boe" in res["Athletes"][0]["FamilyName"].lower()
    assert "johannes" in res["Athletes"][0]["GivenName"].lower()


def test_cisbios():
    res = api.cisbios("BTNOR11605199301")
    assert isinstance(res, dict)
    assert res["FullName"] == "Johannes Thingnes BOE"


def test_all_results():
    # Raphael Poiree
    res = api.all_results("BTFRA10908197401")
    assert isinstance(res, dict)
    assert isinstance(res["Results"], list)
    assert res["Results"][0]["SO"] == 2
    assert len(res["Results"]) == 329


def test_events():
    res = api.events(1819, api.consts.LevelType.BMW_IBU_WC)
    assert isinstance(res, list)
    assert len(res) == 10
    assert res[0]["Level"] == 1
    assert res[-1]["ShortDescription"] == "Oslo Holmenkollen"


def test_competitions():
    # Pokljuka 1819
    res = api.competitions("BT1819SWRLCP01")
    assert isinstance(res, list)
    assert len(res) == 8
    assert res[-1]["ShortDescription"] == "Women's 10km Pursuit"


def test_results():
    # Pokljuka 1819 W PU
    res = api.results("BT1819SWRLCP01SWPU")
    assert isinstance(res, dict)
    assert isinstance(res["Results"], list)
    assert len(res["Results"]) == 60
    assert res["Results"][0]["ResultOrder"] == 1
    assert res["Results"][0]["Name"] == "MAKARAINEN Kaisa"


def test_stats():
    # podiums men stat
    res = api.stats("WCPOD_M", "WCPOD", "ATH", "M")
    assert isinstance(res, dict)
    assert isinstance(res["Rows"], list)
    # in case someone breaks Bjoerndalen's record
    assert int(res["Rows"][0]["Value"]) >= 199


def test_updates():
    res = api.updates()
    assert isinstance(res, dict)
    assert isinstance(res["I"], int)


def test_disciplines():
    res = api.disciplines()
    assert isinstance(res, list)
    assert {"Id": "SP", "Description": "Sprint"} in res


def test_categories():
    res = api.categories()
    assert isinstance(res, list)
    men = next(c for c in res if c["Id"] == "SM")
    assert men["Description"] == "Men"


def test_event_types():
    res = api.event_types()
    assert isinstance(res, list)
    assert {"Id": "BTSWRLCP", "Description": "World Cup", "Level": 1} in res


def test_stat_items():
    res = api.stat_items()
    assert isinstance(res, list)
    wcpod_m = next(i for i in res if i["StatisticId"] == "WCPOD_M")
    assert wcpod_m["StatId"] == "WCPOD"
    assert wcpod_m["AthleteGender"] == "M"


def test_reports():
    res = api.reports("BT2526SWRLCP02SMSP")
    assert isinstance(res, dict)
    assert res["RaceId"] == "BT2526SWRLCP02SMSP"
    assert all(r["URL"].endswith(".pdf") for r in res["Reports"])


def test_session_info():
    res = api.session_info("BT1819SWRLCP09SMMS")
    assert res["Msg"] == "OK"
    assert res["SessionId"] == "bt1819swrlcp09smms"
    assert res["FullUri"].startswith("https://")
    assert api.session_info("BT9999SWRLCP01SMSP")["Msg"] != "OK"


def test_live_data():
    # Oslo 1819 M MS: "D" + base64 raw deflate
    text = api.live_data("BT1819SWRLCP09SMMS")
    assert text.startswith("D")
    changeset = json.loads(
        zlib.decompress(base64.b64decode(text[1:]), -15).decode("utf-8-sig")
    )
    assert changeset["S"] == "bt1819swrlcp09smms"


def test_live_data_plain_json():
    # Nove Mesto 1617 M MS: plain JSON, with non-ASCII text
    text = api.live_data("BT1617SWRLCP03SMMS")
    assert json.loads(text)["S"] == "bt1617swrlcp03smms"
    assert "→ S1" in text
