# VendorShield AI

Third-Party Cybersecurity Risk Assessment Platform — a university cloud computing project.

منصة بتقيّم المخاطر الأمنية للشركات الخارجية (Vendors) قبل ما نشاركهم بياناتنا: الـ Vendor يجاوب على أسئلة ويرفع أدلة، والنظام يحسب درجة الخطورة، والـ AI يحلل المستندات، والنتيجة تظهر في Dashboard وتقارير.

## المميزات
| الميزة | الحالة |
|---|---|
| Login و Roles (Admin / Analyst / Vendor) وسجل أمني | شغال على السيرفر |
| إدارة الـ Vendors ورفع المستندات على S3 | واجهة Demo |
| الأسئلة وحساب الـ Risk Score | واجهة Demo |
| تحليل المستندات بـ Amazon Bedrock | واجهة Demo |
| Dashboard وتقارير | واجهة Demo |

## التقنيات
Python Flask · SQLite · HTML/CSS/JavaScript · AWS (EC2, S3, IAM, Bedrock) · Region `eu-north-1`

## التشغيل (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flask --app app create-admin
flask --app app run
```
افتح http://127.0.0.1:5000 — وللاختبارات: `python -m pytest -v`

## تنظيم المشروع
```
app.py              نقطة التشغيل (بيحمّل الموديولز لوحده)
core/               مشترك: الداتابيز والحماية
web/                مشترك: شكل الموقع والثيم
modules/
  auth/             P1  الدخول والصلاحيات
  vendors/          P2  الـ Vendors و S3
  risk/             P3  الأسئلة والـ Risk Score و EC2
  ai/               P4  Bedrock
  reports/          P5  Dashboard والتقارير والـ Logs
infra/              صلاحيات AWS
docs/               شرح الربط و Git والبرومبت
```

## اقرا قبل ما تبدأ
1. [ازاي ترفع شغلك](docs/GIT_GUIDE.md)
2. [ازاي الأجزاء بتتربط](docs/ARCHITECTURE.md)
3. الـ `README.md` اللي جوه فولدرك
4. [البرومبت والثيم](docs/TEAM_PROMPT.md)
