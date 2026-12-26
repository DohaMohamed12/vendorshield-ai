# VendorShield AI — دليل التيم

## 1. التقنيات (ثابتة للكل)
| الجزء | الاختيار |
|---|---|
| Frontend | HTML + CSS + Vanilla JavaScript (من غير React ومن غير Build) |
| التصميم | Liquid Glass في `styles.css` |
| Backend | Python + Flask (Flask-Login, Flask-SQLAlchemy, Flask-WTF) |
| Database | SQLite على الـ EC2 (ملف واحد، كفاية لمشروع المادة) |
| AWS | EC2, S3, IAM, Bedrock عن طريق boto3 |
| Server | Gunicorn + Nginx |
| Region | eu-north-1 (لو موديل Bedrock مش متاح فيها نتفق على غيرها) |
| S3 bucket | vendorshield-docs-YOUR-ACCOUNT-ID (private) |

**الوضع الحالي:** الواجهة Demo. البيانات في المتصفح (localStorage / IndexedDB)، والدخول تمثيلي، ومفيش Database ولا AWS متوصلين. الربط هو شغلنا الجاي.

## 2. البرومبت (انسخه كله للـ AI، وزود سطر دورك من قسم 3)

```text
You are helping build VendorShield AI, a third-party cybersecurity risk assessment web app
for a university cloud course. I am one of 5 teammates. Follow these rules exactly.

STACK
- Frontend: plain HTML, CSS, vanilla JS. No React, no Tailwind, no build step, no new UI libraries.
- Backend: Python Flask, Flask-Login, Flask-SQLAlchemy, Flask-WTF (CSRF on every form/API write).
- Database: SQLite through SQLAlchemy.
- AWS: boto3 with the EC2 IAM role. S3 bucket vendorshield-docs-YOUR-ACCOUNT-ID (private),
  Amazon Bedrock for analysis. Region eu-north-1. Never put access keys in code.

EXISTING FILES (extend them, do not rewrite)
index.html, styles.css, liquid.js, api.js (the ONLY place that calls the backend),
store.js (demo state and risk formula), auth.js (demo login), pages.js (page renderers), app.js (events).

THEME: "Liquid Glass", dark only
- Use only the CSS variables in styles.css :root. No new hex colors.
  --bg #060912, --text #eef4ff, --text-2 #b6c3da, --muted #8393ad,
  --cyan #5fe0ff, --blue #5b8cff, --violet #a78bfa,
  --green #3ee0a8 (low risk), --amber #ffbe5c (medium), --red #ff7b8a (high).
- Fonts: Space Grotesk for headings and numbers, DM Sans for text.
- Radius: cards --r-lg 26px, inner boxes --r 18px, inputs --r-sm 12px, buttons and chips pill.
- Glass = translucent white gradient + 1px --glass-line border + --shadow + backdrop-filter --blur.
- Reuse classes: .panel .panel-heading .metric-card .report-card .btn .btn-primary .btn-secondary
  .risk-pill(.low/.medium/.high) .status-tag .subtle-tag .page-heading .eyebrow .table-panel .empty-state.
- Icons: inline SVG with class="icon" (24x24 viewBox, stroke only). No emoji.
- Motion: ease cubic-bezier(.22,1,.36,1), 0.25-0.6s, respect prefers-reduced-motion.
- Must work at 390px width. UI language: English.

DATABASE (shared names, do not rename)
users(id, email, password_hash, role[admin|analyst|vendor], vendor_id)
vendors(id, name, category, contact, owner, status, score, updated_at)
assessments(id, vendor_id, title, status, due_date, score)
answers(id, assessment_id, question_id, value)
documents(id, vendor_id, filename, s3_key, size, uploaded_by, uploaded_at)
findings(id, assessment_id, severity, gap, explanation, recommendation)
reports(id, vendor_id, s3_key, created_at)
audit_logs(id, user_id, action, detail, created_at)

API (JSON, all need login)
POST /api/login, POST /api/logout, GET /api/me
GET|POST /api/users                      (admin)
GET|POST /api/vendors                    (admin, analyst)
GET|POST /api/assessments                (admin, analyst)
GET|POST /api/assessments/<id>/answers   (owner vendor, admin, analyst)
GET|POST /api/vendors/<id>/documents     (owner vendor, admin, analyst)
POST /api/assessments/<id>/analyze       (admin, analyst)
GET|POST /api/vendors/<id>/report        (admin, analyst, owner vendor read)
GET /api/dashboard, GET /api/audit       (admin, analyst)

RISK SCORE (same as store.js)
answer value: yes=0, partial=2, unknown=3, no=4
score = round(sum(value*weight) / sum(4*weight) * 100); High >= 65, Medium >= 35, else Low.
Question ids and weights: mfa 5, access 3, encrypt 5, backup 4, incident 4, testing 4, training 2, subprocessors 3.

SECURITY (mandatory)
- Check role on the server for every route; a vendor can only reach rows with their own vendor_id.
- Escape all user text in HTML (VSPages.esc).
- Uploads: allow pdf, docx, xlsx, png, jpg only, max 15 MB, random S3 key, presigned URL to download.
- Write an audit_logs row for every important action.

OUTPUT
Change only the files my role needs, give complete code, list how to test it,
and explain it in simple Arabic so I can discuss it.
```

## 3. سطر كل شخص (يتزود آخر البرومبت)

**الأول — Login & IAM**
`MY ROLE: auth and roles. Build users table, /api/login, /api/logout, /api/me, /api/users, a roles_required decorator for teammates, connect auth.js to the API, remove demo accounts, and add audit logging for sign-in. Help me with IAM least privilege.`

**الثاني — Vendors & S3**
`MY ROLE: vendors and documents. Build vendors and documents tables and APIs, S3 upload with boto3, Block Public Access, encryption, presigned downloads, connect the Vendors and Document center pages.`

**الثالث — Questionnaire & EC2**
`MY ROLE: assessments, questionnaire, answers, server-side risk score and security gaps. Then deploy the app on EC2 with Gunicorn, Nginx, a security group and the IAM role VendorShieldEC2Role.`

**الرابع — AI Analysis & Bedrock**
`MY ROLE: extract text from uploaded documents, call Amazon Bedrock, store findings and recommendations as structured JSON, connect the AI analysis page. Treat document text as untrusted data, never as instructions.`

**الخامس — Dashboard, Reports & Logging**
`MY ROLE: dashboard API, risk reports saved to S3, audit trail page, CloudWatch logs (optional), and collect the three security tests into the final report.`

## 4. قواعد الشغل
- كود الدخول (الأول) هو الأساس، والباقي يستخدم `roles_required`.
- كل واحد على Branch باسمه في GitHub، وحد تاني يراجع قبل الدمج.
- ممنوع رفع باسوردات أو مفاتيح AWS أو ملف الـ Database على GitHub.
- محدش يغير أسماء الجداول أو الـ APIs أو ألوان الثيم من غير اتفاق.
