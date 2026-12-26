# P3 — الأسئلة والـ Risk Score و EC2

**الصفحات:** Assessments · Questionnaire

## المطلوب
**الجداول:** `assessments(id, vendor_id, title, status, due_date, score)` و `answers(id, assessment_id, question_id, value)`

**الـ APIs:**
- `GET|POST /api/assessments` (admin, analyst)
- `GET|POST /api/assessments/<id>/answers` (صاحبها، admin, analyst)

**AWS:** تشغيل المشروع على EC2 بـ Gunicorn و Nginx و Security Group، مع Role `VendorShieldEC2Role`.

**بتستلم:** جدول `vendors` من P2.

**بتسلم:** الإجابات لـ P4، و `vendors.score` لـ P5.

## معادلة الخطورة (تتحسب على السيرفر)
yes=0 · partial=2 · unknown=3 · no=4

`score = round(sum(value*weight) / sum(4*weight) * 100)` — High ≥ 65، Medium ≥ 35.

الأوزان: mfa 5, access 3, encrypt 5, backup 4, incident 4, testing 4, training 2, subprocessors 3.

## ملفاتك
- `routes.py` — الـ APIs
- `models.py` — جداولك (اعمله، واعمله import في `routes.py`)
- `web/pages.js` — صفحاتك. دلوقتي ببيانات Demo (`VSStore`)، وشغلك تستبدلها بـ `VSApi.request`
- `test_risk.py` — اختباراتك

## قاعدة الحماية
```python
from core.security import roles_required, check_vendor_access, audit
```
كل API عليه `@roles_required(...)`، وأي بيانات تخص Vendor معاها `check_vendor_access(vendor_id)`.
