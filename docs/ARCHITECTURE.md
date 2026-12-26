# ازاي كله بيتربط

```mermaid
flowchart LR
  U[المستخدم] --> F[web + modules/*/web]
  F -->|JSON API| B[Flask على EC2]
  B --> A[auth P1]
  B --> V[vendors P2]
  B --> R[risk P3]
  B --> I[ai P4]
  B --> P[reports P5]
  A --> DB[(SQLite)]
  V --> DB
  R --> DB
  I --> DB
  P --> DB
  V --> S3[(S3)]
  I --> S3
  I --> BR[Bedrock]
  P --> S3
```

## الربط أوتوماتيك
- `app.py` بيلف على `modules/` وبيسجل `bp` من `routes.py` بتاع كل موديول. محدش محتاج يعدل `app.py`.
- أي `models.py` يتعمله import من `routes.py`، وجداوله بتتعمل لوحدها.
- واجهة كل موديول في `modules/<name>/web/pages.js` ومتسجلة في `web/index.html`.

## مين بيسلم مين
| من | إلى | التسليم |
|---|---|---|
| P1 | الكل | `roles_required` و `check_vendor_access` و `audit` |
| P2 | P3 | جدول `vendors` (بالـ `id`) |
| P2 | P4 | جدول `documents` (بالـ `s3_key`) |
| P3 | P4 | `assessments` و `answers` |
| P3 | P5 | `vendors.score` و `assessments` |
| P4 | P5 | جدول `findings` |

## ترتيب الدمج
auth (موجود) ← vendors ← risk ← ai ← reports

مش لازم تستنى اللي قبلك: اتفقوا على أسماء الأعمدة (مكتوبة في كل README) واشتغل ببيانات تجريبية.

> جداول SQLite مبتتعدلش لوحدها: لو غيرت أعمدة وانت بتجرب، امسح `instance/vendorshield.db` واعمل `create-admin` تاني.

## الاختبارات الأمنية
| الاختبار | يحضّر | ينفّذ |
|---|---|---|
| S3 | P2 | P3 |
| IAM | P1 | P4 |
| Application Access | P1 و P2 | P5 |
