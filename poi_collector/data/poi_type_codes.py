"""高德 POI 类型代码的统一规范化工具。"""


def normalize_poi_code(code) -> str:
    """将一个 POI 类型码规范为字符串形式的 6 位代码。"""
    if code is None:
        return ""
    value = str(code).strip()
    return value.zfill(6) if value else ""


def normalize_poi_codes(codes) -> list[str]:
    """规范化配置或调用方传入的 POI 类型码集合。"""
    if codes is None:
        return []
    if isinstance(codes, str):
        codes = codes.split("|")
    elif not isinstance(codes, (list, tuple, set)):
        codes = [codes]
    result = []
    for code in codes:
        normalized = normalize_poi_code(code)
        if normalized:
            result.append(normalized)
    return result


def normalize_types_param(types):
    """将高德 API 的 types 参数统一为以 | 分隔的 6 位字符串。"""
    if types is None:
        return None
    return "|".join(normalize_poi_codes(types))
