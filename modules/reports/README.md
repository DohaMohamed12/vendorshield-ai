# P5 — Dashboard والتقارير والـ Logs

**الصفحات:** Overview · Risk reports · Audit trail

## المطلوب
**الجداول:** `reports(id, vendor_id, s3_key, created_at)` — وجدول `audit_logs` موجود في `core/models.py`

**الـ APIs:**
- `GET /api/dashboard` و `GET /api/audit` (admin, analyst)
- `GET|POST /api/vendors/<id>/report`

**AWS:** حفظ التقارير على S3، و CloudWatch / CloudTrail اختياري. وبتجمع نتائج الاختبارات التلاتة.

**بتستلم:** `vendors.score` من P3 و `findings` من P4.

**بتسلم:** التقرير النهائي.

## ملفاتك
- `routes.py` — الـ APIs
- `models.py` — جداولك (اعمله، واعمله import في `routes.py`)
- `web/pages.js` — صفحاتك. دلوقتي ببيانات Demo (`VSStore`)، وشغلك تستبدلها بـ `VSApi.request`
- `test_reports.py` — اختباراتك

## قاعدة الحماية
```python
from core.security import roles_required, check_vendor_access, audit
```
كل API عليه `@roles_required(...)`، وأي بيانات تخص Vendor معاها `check_vendor_access(vendor_id)`.
