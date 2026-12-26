# P1 — الدخول والصلاحيات + IAM

**الصفحات:** Login · Users & access · Settings

## اللي جاهز
- `POST /api/login` و `/api/logout` و `GET /api/me`
- `GET|POST /api/users` وإيقاف/تشغيل الحساب، و `GET /api/security-events`
- `roles_required` و `check_vendor_access` و `audit` في `core/security.py`

## Application Access Control Test
`python -m pytest modules/auth modules/vendors -v`

| المحاولة | المتوقع |
|---|---|
| طلب من غير دخول | 401 |
| Vendor أو Analyst يطلب `/api/users` | 403 |
| Vendor 1 يطلب `/api/vendors/2` | 403 |
| حساب متوقف | 401 |
| 5 محاولات غلط | 429 |
| من غير CSRF token | 400 |

## IAM
- [ ] MFA على `admin`
- [ ] Policy `vendor-shield-app-policy` بمحتوى `infra/iam-policy.json`
- [ ] Role `VendorShieldEC2Role` عليه الـ Policy
- [x] مستخدم `iam-test` وصورة رفض S3
- [ ] صلاحية Bedrock، ومسح `iam-test` بعد الاختبار

## أسئلة المناقشة
- **Authentication و Authorization؟** إنت مين، ومسموحلك بإيه.
- **الباسورد؟** متخزن Hash بـ salt.
- **ليه الفحص على السيرفر؟** المتصفح المستخدم يقدر يغيره.
- **CSRF؟** موقع تاني يبعت طلب باسمك، والـ Token بيمنعه.
- **IAM User و Role؟** User لشخص، Role لخدمة بصلاحيات مؤقتة من غير مفاتيح.
- **Least Privilege؟** أقل صلاحيات تكفي الشغل.

## حدود
عداد المحاولات في الذاكرة. وعلى EC2 محتاجين HTTPS و `HTTPS=1` و `SECRET_KEY` ثابت.
