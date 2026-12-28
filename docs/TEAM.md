# مين مسؤول عن إيه

الكود متقسم طبقات، وده لازم يفضل كده عشان `setup.sh` يشتغل. فالتقسيم هنا بالملفات.

| الشخص | الملفات (جوه `backend/app`) | AWS |
|---|---|---|
| 1 — Login و Roles | `api/deps.py`, `api/routes/auth.py`, `api/routes/users.py`, `core/security.py`, `core/ratelimit.py` | IAM، ومساعد S3 |
| 2 — Vendors والرفع | `api/routes/vendors.py`, `api/routes/documents.py`, `services/documents.py`, `storage/` | S3، ومساعد EC2 |
| 3 — الأسئلة والـ Score | `api/routes/questionnaires.py`, `api/routes/assessments.py`, `services/assessments.py`, `services/scoring.py` | EC2، ومساعد Bedrock |
| 4 — AI | `ai/` | Bedrock، ومساعد Logging |
| 5 — Dashboard والتقارير | `api/routes/insights.py`, `api/routes/reports.py`, `services/reports.py`, `services/portfolio.py`, `services/audit.py` | CloudWatch و CloudTrail، ومساعد IAM |

## الشغل على Git
```
git checkout main && git pull
git checkout -b feature/اسم-التاسك
git add .
git commit -m "وصف التعديل"
git push -u origin feature/اسم-التاسك
```
وبعدها Pull Request على `main`. ممنوع رفع باسوردات أو keys أو ملف `.pem` أو الداتابيز.
