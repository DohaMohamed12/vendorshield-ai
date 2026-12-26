# P4 — تحليل AI بـ Bedrock

**الصفحات:** AI analysis

## المطلوب
**الجداول:** `findings(id, assessment_id, severity, gap, explanation, recommendation)`

**الـ APIs:**
- `POST /api/assessments/<id>/analyze` (admin, analyst)

**AWS:** Amazon Bedrock. اختار موديل متاح في الـ Region وادي P1 اسمه عشان يضيف صلاحيته.

**بتستلم:** `documents` من P2 و `answers` من P3.

**بتسلم:** `findings` لـ P5.

## مهم
نص المستند بيانات بس، مش تعليمات للموديل. وخلي الرد JSON وتحقق منه قبل الحفظ.

## ملفاتك
- `routes.py` — الـ APIs
- `models.py` — جداولك (اعمله، واعمله import في `routes.py`)
- `web/pages.js` — صفحاتك. دلوقتي ببيانات Demo (`VSStore`)، وشغلك تستبدلها بـ `VSApi.request`
- `test_ai.py` — اختباراتك

## قاعدة الحماية
```python
from core.security import roles_required, check_vendor_access, audit
```
كل API عليه `@roles_required(...)`، وأي بيانات تخص Vendor معاها `check_vendor_access(vendor_id)`.
