# ازاي ترفع شغلك

## أول مرة بس
1. اقبل دعوة GitHub اللي هتيجي على الإيميل.
2. ```
   git clone https://github.com/DohaMohamed12/vendorshield-ai
   cd vendorshield-ai
   git config user.name "اسمك"
   git config user.email "إيميل حسابك على GitHub"
   ```

## كل ما تشتغل
```
git checkout main
git pull
git checkout -b feature/vendors          # اسم الموديول بتاعك
# اشتغل جوه فولدرك
python -m pytest                         # لازم كله ينجح
git status                               # راجع الملفات قبل الرفع
git add modules/vendors                  # فولدرك
git commit -m "Add vendors API"
git push -u origin feature/vendors
```
بعدها على GitHub: **Compare & pull request** ← حد تاني من التيم يراجع ← **Merge**.

## فين أرفع؟
| أنت | الفولدر | الـ Branch |
|---|---|---|
| P1 | `modules/auth` و `core` و `infra` | `feature/auth` |
| P2 | `modules/vendors` | `feature/vendors` |
| P3 | `modules/risk` | `feature/risk` |
| P4 | `modules/ai` | `feature/ai` |
| P5 | `modules/reports` | `feature/reports` |

## ملفات مشتركة (`app.py` و `core/` و `web/` و `requirements.txt`)
لو محتاج تعدل فيها: قول للتيم الأول، واعملها في Pull Request صغير لوحده.

## ممنوع
- `git push` على `main` علطول.
- رفع باسوردات أو AWS keys أو ملف الداتابيز.

## لو حصل Conflict
`git checkout main && git pull` وبعدين `git checkout feature/... && git merge main`، وحل الأماكن المتعلّمة، ولو مش فاهم اسأل صاحب الملف.
