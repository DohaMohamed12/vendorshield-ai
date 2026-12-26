# الدور الأول: الدخول والصلاحيات + IAM

## التشغيل (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flask --app app create-admin
flask --app app run
```
افتحي http://127.0.0.1:5000 (متفتحيش index.html مباشرة).
الجدول اسمه دلوقتي `users`، فلازم تعملي `create-admin` من جديد حتى لو عندك نسخة قديمة.

## إيه اللي حقيقي وإيه Demo
- **حقيقي على السيرفر:** Login/Logout، الـ Roles، إدارة المستخدمين، سجل الأحداث، عزل `/api/vendors/<id>`.
- **لسه Demo في المتصفح:** الـ Vendors والأسئلة والمستندات والتقارير. عزلها في الشاشة بس، ولازم أصحابها يعملوا APIs ويستخدموا الحماية.

## للتيم
```python
@app.get("/api/vendors/<int:vendor_id>/documents")
@roles_required("admin", "analyst", "vendor")
def documents(vendor_id):
    check_vendor_access(vendor_id)
```

## Application Access Control Test
للتشغيل: `pytest -v`

| المحاولة | المتوقع |
|---|---|
| طلب `/api/users` من غير دخول | 401 |
| Vendor أو Analyst يطلب `/api/users` | 403 |
| Vendor 1 يطلب `/api/vendors/2` | 403 |
| مستخدم اتوقف حسابه | 401 |
| 5 محاولات دخول غلط | 429 |
| طلب من غير CSRF token | 400 |

للـ Screenshots: ادخلي كـ vendor واكتبي `/api/users` و `/api/vendors/2` في الرابط.

## IAM (جوه حساب AWS)
- [ ] MFA على `admin`
- [ ] Policy `vendor-shield-app-policy` بمحتوى `iam-policy.json`
- [ ] Role `VendorShieldEC2Role` للـ EC2 عليه الـ Policy
- [x] مستخدم `iam-test` بـ `AmazonEC2ReadOnlyAccess` وصورة رفض S3
- [ ] بعدين: صلاحية Bedrock للموديل اللي الرابع يختاره، ومسح `iam-test` بعد الاختبار

## أسئلة المناقشة
- **Authentication و Authorization؟** الأول: إنت مين. التاني: مسموحلك بإيه.
- **الباسورد متخزن إزاي؟** Hash بـ salt، مش النص نفسه.
- **ليه الفحص على السيرفر؟** لأن أي حاجة في المتصفح المستخدم يقدر يغيرها.
- **CSRF؟** موقع تاني يبعت طلب باسمك، والـ Token بيمنعه.
- **Brute force؟** بعد 5 محاولات غلط الإيميل بيتقفل 5 دقايق.
- **IAM User و Role؟** User لشخص، Role لخدمة وبصلاحيات مؤقتة من غير مفاتيح.
- **Least Privilege؟** كل واحد ياخد أقل صلاحيات تكفي شغله.

## حدود لازم تعرفيها
عداد المحاولات في الذاكرة وبيتصفر مع إعادة التشغيل. ومحتاجين HTTPS على EC2 (وساعتها `HTTPS=1` و `SECRET_KEY` ثابت).
