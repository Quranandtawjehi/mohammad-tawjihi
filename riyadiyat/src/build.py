import sys, os, json, importlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

UNITS = [
    {"n": 1, "t": "الاقترانات والمقادير الجبرية", "lessons": [
        {"n": 1, "t": "الاقترانات المتشعّبة"}, {"n": 2, "t": "حل معادلات القيمة المطلقة ومتبايناتها"},
        {"n": 3, "t": "نظريتا الباقي والعوامل"}, {"n": 4, "t": "الكسور الجزئية"}, {"n": 9, "t": "اختبار نهاية الوحدة ومراجعة"}]},
    {"n": 2, "t": "الاقترانات المثلثية", "lessons": [
        {"n": 1, "t": "قياس الزاوية بالراديان"}, {"n": 2, "t": "الاقترانات المثلثية"},
        {"n": 3, "t": "تمثيل الاقترانات الجيبية بيانيًّا"}, {"n": 9, "t": "اختبار نهاية الوحدة ومراجعة"}]},
    {"n": 3, "t": "النهايات والمشتقات", "lessons": [
        {"n": 1, "t": "النهايات والاتصال"}, {"n": 2, "t": "الاشتقاق"}, {"n": 3, "t": "القيم العظمى والصغرى"},
        {"n": 4, "t": "المشتقة الثانية وتطبيقاتها"}, {"n": 5, "t": "تطبيقات القيم القصوى"}, {"n": 6, "t": "قاعدة السلسلة"},
        {"n": 9, "t": "اختبار نهاية الوحدة ومراجعة"}]},
]

mods = sorted(f[:-3] for f in os.listdir(os.path.dirname(os.path.abspath(__file__))) if re.match(r"u\d", f))
for md in mods:
    importlib.import_module(md)

qs, seen = [], set()
for q in lib.QS:
    k = re.sub(r"\s+", "", q["q"]) + "|" + q["o"][q["a"]]
    if k in seen:
        continue
    seen.add(k)
    assert len(set(q["o"])) == 4
    qs.append(q)
# keep only lessons with questions listed
out = {"units": UNITS, "qs": qs}
json.dump(out, open(os.path.join(lib.ROOT, "data.json"), "w"), ensure_ascii=False, separators=(",", ":"))
from collections import Counter
c = Counter((q["u"], q["l"]) for q in qs)
print(len(qs), dict(sorted(c.items())))
