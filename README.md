# VendorShield AI

منصة بتقيّم المخاطر الأمنية للشركات الخارجية (Vendors) قبل ما نشاركهم بياناتنا — a university cloud computing project.

الـ Vendor يجاوب على 22 سؤال ويرفع PDF، الـ AI يقارن الإجابات بالملفات، الـ Analyst يراجع، ويطلع تقرير ودرجة خطورة من 0 لـ 100.

## التقنيات
React (ملفات جاهزة في `web/`) · FastAPI · SQLite · AWS: EC2, S3, IAM, Bedrock, CloudWatch, CloudTrail (`us-east-1`)

## تنظيم المشروع
| المكان | فيه إيه |
|---|---|
| `backend/app/api/` | الـ APIs والصلاحيات |
| `backend/app/core/` | الإعدادات والحماية والداتابيز |
| `backend/app/models/` و `schemas/` | الجداول وشكل البيانات |
| `backend/app/services/` | منطق الشغل (التقييم، الدرجة، التقارير) |
| `backend/app/ai/` و `storage/` | Bedrock و S3 |
| `backend/scripts/` | أدوات التشغيل والفحص |
| `web/` | الواجهة بعد الـ build |
| `setup.sh`, `nginx.conf`, `vendorshield.service`, `cloudwatch*` | التشغيل على EC2 |

مين مسؤول عن إيه: [docs/TEAM.md](docs/TEAM.md)

## التشغيل على EC2 (Ubuntu 24.04)
```
git clone https://github.com/DohaMohamed12/vendorshield-ai
cd vendorshield-ai
sudo REGION=us-east-1 MODEL=us.amazon.nova-2-lite-v1:0 bash setup.sh YOUR_BUCKET_NAME
sudo bash cloudwatch.sh
```
محتاج Elastic IP و IAM Role متركب على السيرفر.
