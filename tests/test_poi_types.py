"""POI 类型代码链路测试：目录、类型树、配置恢复和 API 请求边界。"""
import json
import os
from pathlib import Path

import pytest

from poi_collector.core.amap_client import AMapClient
from poi_collector.data.poi_type_codes import normalize_poi_code, normalize_types_param


TYPES_PATH = Path(__file__).parents[1] / "poi_collector" / "data" / "poi_types.json"


EXPECTED_CODES = {
    "汽车服务": "010000",
    "餐饮服务": "050000",
    "餐饮服务 > 中餐厅 > 特色/地方风味餐厅": "050118",
    "购物服务": "060000",
    "购物服务 > 专卖店 > 土特产专卖店": "061214",
    "体育休闲服务": "080000",
    "体育休闲服务 > 休闲场所": "080500",
    "体育休闲服务 > 休闲场所 > 采摘园": "080503",
    "住宿服务": "100000",
    "风景名胜": "110000",
    "科教文化服务 > 博物馆": "140100",
    "公司企业 > 农林牧渔基地": "170400",
}


@pytest.mark.parametrize(
    ("code", "expected"),
    [
        (10000, "010000"),
        (50118, "050118"),
        (60000, "060000"),
        (61214, "061214"),
        (70000, "070000"),
        (80000, "080000"),
        (80503, "080503"),
        (90000, "090000"),
        (100000, "100000"),
        (110000, "110000"),
        (140100, "140100"),
        (170400, "170400"),
    ],
)
def test_normalize_poi_code(code, expected):
    assert normalize_poi_code(code) == expected


def test_catalog_codes_are_six_digit_strings_and_include_requested_mappings():
    data = json.loads(TYPES_PATH.read_text(encoding="utf-8"))
    assert data
    assert all(isinstance(item.get("code"), str) for item in data)
    assert all(item["code"].isdigit() and len(item["code"]) == 6 for item in data)

    by_name = {item["name"]: item["code"] for item in data}
    assert {name: by_name[name] for name in EXPECTED_CODES} == EXPECTED_CODES


def test_types_are_normalized_at_amap_request_boundary():
    class FakeResponse:
        def json(self):
            return {"status": "1", "count": "0", "pois": []}

    class FakeSession:
        def __init__(self):
            self.params = None

        def get(self, url, params, timeout):
            self.params = dict(params)
            return FakeResponse()

    client = AMapClient(["test-key"])
    session = FakeSession()
    client.session = session
    client._call("/text", {"types": "10000|50118|80000|80503|100000"})

    assert session.params["types"] == "010000|050118|080000|080503|100000"


def test_normalize_types_param_accepts_config_code_values():
    assert normalize_types_param([10000, "80503", "100000"]) == "010000|080503|100000"
    assert normalize_types_param(80503) == "080503"
    assert normalize_poi_code("") == ""
    assert normalize_types_param("") == ""


def test_normalize_poi_response_keeps_typecode_as_six_digit_string():
    normalized = AMapClient._normalize({"typecode": 80503})
    assert normalized["typecode"] == "080503"


@pytest.fixture(scope="module")
def qt_app():
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    pytest.importorskip("PySide6")
    from PySide6.QtWidgets import QApplication

    return QApplication.instance() or QApplication([])


@pytest.mark.parametrize(
    ("legacy_code", "expected"),
    [
        ("10000", "010000"),
        ("50000", "050000"),
        ("50118", "050118"),
        ("60000", "060000"),
        ("61214", "061214"),
        ("80000", "080000"),
        ("80500", "080500"),
        ("80503", "080503"),
        ("100000", "100000"),
        ("110000", "110000"),
        ("140100", "140100"),
        ("170400", "170400"),
    ],
)
def test_poi_type_list_returns_normalized_codes_after_config_restore(
        qt_app, legacy_code, expected):
    from poi_collector.gui.widgets import PoiTypeList

    widget = PoiTypeList()
    widget.set_checked_codes([legacy_code])

    assert widget.selected_codes() == [expected]


def test_config_panel_saves_and_loads_normalized_types(qt_app):
    from poi_collector.gui.config_panel import ConfigPanel

    panel = ConfigPanel()
    panel.set_config({"types": "80503"})
    assert panel.type_list.selected_codes() == ["080503"]
    assert panel.get_config()["types"] == ["080503"]
