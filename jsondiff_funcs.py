"""مولّد تلقائياً — مكتبة jsondiff لـ APL.

مكتبة jsondiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsondiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONDIFF_FUNCS = {
    "جسونديف_باتش": "jsondiff.patch",
    "جسونديف_جسون_دومبير": "jsondiff.JsonDumper",
    "جسونديف_جسون_ديف_سينتاكس": "jsondiff.JsonDiffSyntax",
    "جسونديف_جسون_ديف_سينتاكس_باتش": "jsondiff.JsonDiffSyntax.patch",
    "جسونديف_جسون_ديف_سينتاكس_ونباتش": "jsondiff.JsonDiffSyntax.unpatch",
    "جسونديف_جسون_ديف_سينتاكس_يميت_ضبط_ديف": "jsondiff.JsonDiffSyntax.emit_set_diff",
    "جسونديف_جسون_ديف_سينتاكس_يميت_قائمة_ديف": "jsondiff.JsonDiffSyntax.emit_list_diff",
    "جسونديف_جسون_ديف_سينتاكس_يميت_قاموس_ديف": "jsondiff.JsonDiffSyntax.emit_dict_diff",
    "جسونديف_جسون_ديف_سينتاكس_يميت_قيمة_ديف": "jsondiff.JsonDiffSyntax.emit_value_diff",
    "جسونديف_جسون_ديفير": "jsondiff.JsonDiffer",
    "جسونديف_جسون_ديفير_باتش": "jsondiff.JsonDiffer.patch",
    "جسونديف_جسون_ديفير_ديف": "jsondiff.JsonDiffer.diff",
    "جسونديف_جسون_ديفير_سيميلاريتي": "jsondiff.JsonDiffer.similarity",
    "جسونديف_جسون_ديفير_مارشال": "jsondiff.JsonDiffer.marshal",
    "جسونديف_جسون_ديفير_ونباتش": "jsondiff.JsonDiffer.unpatch",
    "جسونديف_جسون_ديفير_ونمارشال": "jsondiff.JsonDiffer.unmarshal",
    "جسونديف_جسون_لودير": "jsondiff.JsonLoader",
    "جسونديف_ديف": "jsondiff.diff",
    "جسونديف_سيرياليزير": "jsondiff.Serializer",
    "جسونديف_سيرياليزير_ديسيرياليز_ملف": "jsondiff.Serializer.deserialize_file",
    "جسونديف_سيرياليزير_سيرياليز_بيانات": "jsondiff.Serializer.serialize_data",
    "جسونديف_سيمبولس_سيمبول": "jsondiff.symbols.Symbol",
    "جسونديف_سيميلاريتي": "jsondiff.similarity",
    "جسونديف_كلي_حمّل_ملف": "jsondiff.cli.load_file",
    "جسونديف_كلي_مين": "jsondiff.cli.main",
    "جسونديف_كومباكت_جسون_ديف_سينتاكس": "jsondiff.CompactJsonDiffSyntax",
    "جسونديف_كومباكت_جسون_ديف_سينتاكس_باتش": "jsondiff.CompactJsonDiffSyntax.patch",
    "جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_ضبط_ديف": "jsondiff.CompactJsonDiffSyntax.emit_set_diff",
    "جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_قائمة_ديف": "jsondiff.CompactJsonDiffSyntax.emit_list_diff",
    "جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_قاموس_ديف": "jsondiff.CompactJsonDiffSyntax.emit_dict_diff",
    "جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_قيمة_ديف": "jsondiff.CompactJsonDiffSyntax.emit_value_diff",
    "جسونديف_متماثل_جسون_ديف_سينتاكس": "jsondiff.SymmetricJsonDiffSyntax",
    "جسونديف_متماثل_جسون_ديف_سينتاكس_باتش": "jsondiff.SymmetricJsonDiffSyntax.patch",
    "جسونديف_متماثل_جسون_ديف_سينتاكس_ونباتش": "jsondiff.SymmetricJsonDiffSyntax.unpatch",
    "جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_ضبط_ديف": "jsondiff.SymmetricJsonDiffSyntax.emit_set_diff",
    "جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_قائمة_ديف": "jsondiff.SymmetricJsonDiffSyntax.emit_list_diff",
    "جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_قاموس_ديف": "jsondiff.SymmetricJsonDiffSyntax.emit_dict_diff",
    "جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_قيمة_ديف": "jsondiff.SymmetricJsonDiffSyntax.emit_value_diff",
    "جسونديف_يامل_دومبير": "jsondiff.YamlDumper",
    "جسونديف_يامل_لودير": "jsondiff.YamlLoader",
    "جسونديف_يكسبليسيت_جسون_ديف_سينتاكس": "jsondiff.ExplicitJsonDiffSyntax",
    "جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_ضبط_ديف": "jsondiff.ExplicitJsonDiffSyntax.emit_set_diff",
    "جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_قائمة_ديف": "jsondiff.ExplicitJsonDiffSyntax.emit_list_diff",
    "جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_قاموس_ديف": "jsondiff.ExplicitJsonDiffSyntax.emit_dict_diff",
    "جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_قيمة_ديف": "jsondiff.ExplicitJsonDiffSyntax.emit_value_diff",
    "جسونديف_يمين_فقط_جسون_ديف_سينتاكس": "jsondiff.RightOnlyJsonDiffSyntax",
    "جسونديف_يمين_فقط_جسون_ديف_سينتاكس_يميت_قائمة_ديف": "jsondiff.RightOnlyJsonDiffSyntax.emit_list_diff",
    "جسونديف_يمين_فقط_جسون_ديف_سينتاكس_يميت_قاموس_ديف": "jsondiff.RightOnlyJsonDiffSyntax.emit_dict_diff",
}

JSONDIFF_CONSTS = {
}

IMPORT_MODULES = ['jsondiff', 'jsondiff.cli', 'jsondiff.symbols']
IMPORT_CHECK = r"(?<![\w.])(?:jsondiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONDIFF_HELP = [
    "# jsondiff - مكتبة jsondiff للغة APL",
]

_JSONDIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsondiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONDIFF_CONSTS:
        return JSONDIFF_CONSTS[word]
    if word in JSONDIFF_FUNCS:
        return JSONDIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONDIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONDIFF_TOKEN.sub(_jsondiff_replace, text)
