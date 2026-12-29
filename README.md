Last updated: 2026-12-04

# مكتبة jsondiff للغة APL

مكتبة jsondiff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsondiff`.

## التثبيت

```
عمار مكتبة تحميل jsondiff
```

أو من داخل مشروعك:

```apl
استورد jsondiff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsondiff`، فلازم تكون متسطبة:

```
pip install jsondiff
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 48، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونديف_باتش` | `jsondiff.patch` | دالة |
| `جسونديف_جسون_دومبير` | `jsondiff.JsonDumper` | دالة |
| `جسونديف_جسون_ديف_سينتاكس` | `jsondiff.JsonDiffSyntax` | دالة |
| `جسونديف_جسون_ديف_سينتاكس_باتش` | `jsondiff.JsonDiffSyntax.patch` | دالة |
| `جسونديف_جسون_ديف_سينتاكس_ونباتش` | `jsondiff.JsonDiffSyntax.unpatch` | دالة |
| `جسونديف_جسون_ديف_سينتاكس_يميت_ضبط_ديف` | `jsondiff.JsonDiffSyntax.emit_set_diff` | دالة |
| `جسونديف_جسون_ديف_سينتاكس_يميت_قائمة_ديف` | `jsondiff.JsonDiffSyntax.emit_list_diff` | دالة |
| `جسونديف_جسون_ديف_سينتاكس_يميت_قاموس_ديف` | `jsondiff.JsonDiffSyntax.emit_dict_diff` | دالة |
| `جسونديف_جسون_ديف_سينتاكس_يميت_قيمة_ديف` | `jsondiff.JsonDiffSyntax.emit_value_diff` | دالة |
| `جسونديف_جسون_ديفير` | `jsondiff.JsonDiffer` | دالة |
| `جسونديف_جسون_ديفير_باتش` | `jsondiff.JsonDiffer.patch` | دالة |
| `جسونديف_جسون_ديفير_ديف` | `jsondiff.JsonDiffer.diff` | دالة |
| `جسونديف_جسون_ديفير_سيميلاريتي` | `jsondiff.JsonDiffer.similarity` | دالة |
| `جسونديف_جسون_ديفير_مارشال` | `jsondiff.JsonDiffer.marshal` | دالة |
| `جسونديف_جسون_ديفير_ونباتش` | `jsondiff.JsonDiffer.unpatch` | دالة |
| `جسونديف_جسون_ديفير_ونمارشال` | `jsondiff.JsonDiffer.unmarshal` | دالة |
| `جسونديف_جسون_لودير` | `jsondiff.JsonLoader` | دالة |
| `جسونديف_ديف` | `jsondiff.diff` | دالة |
| `جسونديف_سيرياليزير` | `jsondiff.Serializer` | دالة |
| `جسونديف_سيرياليزير_ديسيرياليز_ملف` | `jsondiff.Serializer.deserialize_file` | دالة |
| `جسونديف_سيرياليزير_سيرياليز_بيانات` | `jsondiff.Serializer.serialize_data` | دالة |
| `جسونديف_سيمبولس_سيمبول` | `jsondiff.symbols.Symbol` | دالة |
| `جسونديف_سيميلاريتي` | `jsondiff.similarity` | دالة |
| `جسونديف_كلي_حمّل_ملف` | `jsondiff.cli.load_file` | دالة |
| `جسونديف_كلي_مين` | `jsondiff.cli.main` | دالة |
| `جسونديف_كومباكت_جسون_ديف_سينتاكس` | `jsondiff.CompactJsonDiffSyntax` | دالة |
| `جسونديف_كومباكت_جسون_ديف_سينتاكس_باتش` | `jsondiff.CompactJsonDiffSyntax.patch` | دالة |
| `جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_ضبط_ديف` | `jsondiff.CompactJsonDiffSyntax.emit_set_diff` | دالة |
| `جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_قائمة_ديف` | `jsondiff.CompactJsonDiffSyntax.emit_list_diff` | دالة |
| `جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_قاموس_ديف` | `jsondiff.CompactJsonDiffSyntax.emit_dict_diff` | دالة |
| `جسونديف_كومباكت_جسون_ديف_سينتاكس_يميت_قيمة_ديف` | `jsondiff.CompactJsonDiffSyntax.emit_value_diff` | دالة |
| `جسونديف_متماثل_جسون_ديف_سينتاكس` | `jsondiff.SymmetricJsonDiffSyntax` | دالة |
| `جسونديف_متماثل_جسون_ديف_سينتاكس_باتش` | `jsondiff.SymmetricJsonDiffSyntax.patch` | دالة |
| `جسونديف_متماثل_جسون_ديف_سينتاكس_ونباتش` | `jsondiff.SymmetricJsonDiffSyntax.unpatch` | دالة |
| `جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_ضبط_ديف` | `jsondiff.SymmetricJsonDiffSyntax.emit_set_diff` | دالة |
| `جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_قائمة_ديف` | `jsondiff.SymmetricJsonDiffSyntax.emit_list_diff` | دالة |
| `جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_قاموس_ديف` | `jsondiff.SymmetricJsonDiffSyntax.emit_dict_diff` | دالة |
| `جسونديف_متماثل_جسون_ديف_سينتاكس_يميت_قيمة_ديف` | `jsondiff.SymmetricJsonDiffSyntax.emit_value_diff` | دالة |
| `جسونديف_يامل_دومبير` | `jsondiff.YamlDumper` | دالة |
| `جسونديف_يامل_لودير` | `jsondiff.YamlLoader` | دالة |
| `جسونديف_يكسبليسيت_جسون_ديف_سينتاكس` | `jsondiff.ExplicitJsonDiffSyntax` | دالة |
| `جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_ضبط_ديف` | `jsondiff.ExplicitJsonDiffSyntax.emit_set_diff` | دالة |
| `جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_قائمة_ديف` | `jsondiff.ExplicitJsonDiffSyntax.emit_list_diff` | دالة |
| `جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_قاموس_ديف` | `jsondiff.ExplicitJsonDiffSyntax.emit_dict_diff` | دالة |
| `جسونديف_يكسبليسيت_جسون_ديف_سينتاكس_يميت_قيمة_ديف` | `jsondiff.ExplicitJsonDiffSyntax.emit_value_diff` | دالة |
| `جسونديف_يمين_فقط_جسون_ديف_سينتاكس` | `jsondiff.RightOnlyJsonDiffSyntax` | دالة |
| `جسونديف_يمين_فقط_جسون_ديف_سينتاكس_يميت_قائمة_ديف` | `jsondiff.RightOnlyJsonDiffSyntax.emit_list_diff` | دالة |
| `جسونديف_يمين_فقط_جسون_ديف_سينتاكس_يميت_قاموس_ديف` | `jsondiff.RightOnlyJsonDiffSyntax.emit_dict_diff` | دالة |
