# P2 — Vendors و S3

**الصفحات:** Vendors · Document center

## المطلوب
**الجداول:** `vendors(id, name, category, contact, owner, status, score, updated_at)` و `documents(id, vendor_id, filename, s3_key, size, uploaded_by, uploaded_at)`

**الـ APIs:**
- `GET|POST /api/vendors` (admin, analyst)
- `GET|POST /api/vendors/<id>/documents` (صاحبها، admin, analyst)
- `GET /api/vendors/<id>` موجود، كمّل بياناته

**AWS:** Bucket خاص، Block Public Access، Encryption، ورفع بـ `boto3` (ضيفه في `requirements.txt`) وتحميل بـ presigned URL. اختبار S3 بينفذه P3.

**بتستلم:** الدخول والصلاحيات من P1.

**بتسلم:** `vendors.id` لـ P3، و `documents.s3_key` لـ P4.

## ملحوظة
`VSApi.request` بيبعت JSON بس. رفع الملفات محتاج دالة `FormData` في `web/js/api.js` (ملف مشترك، بـ Pull Request لوحده).

المسموح: pdf, docx, xlsx, png, jpg بحد 15 MB.

## ملفاتك
- `routes.py` — الـ APIs
- `models.py` — جداولك (اعمله، واعمله import في `routes.py`)
- `web/pages.js` — صفحاتك. دلوقتي ببيانات Demo (`VSStore`)، وشغلك تستبدلها بـ `VSApi.request`
- `test_vendors.py` — اختباراتك

## قاعدة الحماية
```python
from core.security import roles_required, check_vendor_access, audit
```
كل API عليه `@roles_required(...)`، وأي بيانات تخص Vendor معاها `check_vendor_access(vendor_id)`.
