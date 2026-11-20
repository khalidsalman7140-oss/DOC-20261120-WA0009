# AlFarouq AI — Documentation portal for 0.3.0a1

موقع مستقل؛ لا يغيّر المكتبة. حقوق التأليف لخالد سلمان، الكود Apache-2.0 وصورة المؤسس وفق `FOUNDER-LICENSE.txt`. لا يتضمن دليل المالك الخاص أو قاعدة بيانات تشغيلية أو مفاتيح. Public documentation and source excerpts are versioned with the 0.3.0a1 release.

## تشغيل محلي / Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -c 'import secrets; print(secrets.token_urlsafe(32))'
# Set ADMIN_PASSWORD to the generated value in your local shell, not in code.
uvicorn app:app --host 127.0.0.1 --port 8678
```

افتح `http://127.0.0.1:8678/ar/`. في Windows فعّل `.\.venv\Scripts\Activate.ps1` واضبط المتغيرات عبر `$env:NAME`. اللوحة `/ar/admin` أو اضغط صورة خالد في صفحة التواصل 30 مرة. «أبو روما» عنوان مرئي فقط. لا تُستخدم هذه العبارة للدخول. المستخدم يرسل رسالة تصل إلى صندوق اللوحة؛ تُسلّم الردود في موقعك باستخدام رمز يتسلمه الزائر. **لا بريد أو واتساب تلقائي**. الرمز سري؛ فقدانه يعني فقدان الوصول للرد. لا تخزن بيانات حساسة عبر نموذج التواصل. ضع سياسة احتفاظ وحذف ونسخ احتياطي قبل الجمهور. عداد الزيارات تقريبي يستند إلى كوكي لمدة يوم؛ لا يعد أشخاصاً فريدين. التخزين SQLite لمثيل/عامل واحد. الإدارة ليست MFA أو تدقيقاً أمنياً إنتاجياً.

## OpenRouter (optional)

Set `OPENROUTER_API_KEY` and `OPENROUTER_MODEL` as **server-side environment variables** or via your hosting secrets manager. The site never asks visitors for a key. Use a budget-limited key. Only after the visitor opts in, relevant public excerpts and the question are sent to OpenRouter. No private owner guide, support inbox, API key or training run is used. Local search works without credentials. Configure provider/data terms, rate protection and budgets before public exposure. The local fallback and UX were tested; no live OpenRouter inference or guarantee of answer accuracy.

## Render Blueprint

1. Push **only this site folder** to a repository you control; do not include private release archives, API keys, `.env` or databases.
2. Render Dashboard → New → Blueprint → connect the repository and select this `render.yaml`. Use one worker. Set `PUBLIC_ORIGIN` to the exact final `https://...` origin, no trailing slash. `SECURE_COOKIES=1` is for HTTPS only. Read or rotate `ADMIN_PASSWORD` in the Dashboard; choose a unique random value.
3. Add optional OpenRouter secrets. Confirm the build, visit `/healthz`, use the contact form and test the complete reply flow.
4. The default blueprint selects **free** and uses ephemeral local SQLite: messages, stats and sessions may disappear at restart/redeploy. For durable use, choose a disk-capable plan, mount a persistent disk at `/var/data`, and set `DATABASE_PATH=/var/data/site.sqlite3`. No multi-instance deployment with this SQLite design. https://render.com/docs/disks
5. Verify the deployed pages and any provider request yourself; no Render deployment was performed as part of delivery. Manual association and authorization of your account are required.

## Evidence and recreation

`site-verification.json` records local Chromium checks. `verify.py` needs Playwright + Chromium, a disposable DB and a configured `ADMIN_PASSWORD`. It writes test messages, so **never run against production**. `static/benchmarks.json` includes raw runs and results; `bench.py` needs the same optional engines and `MODEL` set to a trusted local SmolLM2 directory. Run benchmarks on Linux (`ru_maxrss` KiB). `build.py` needs Markdown, an installed 0.3.0a1 library and `ALFAROUQ_SOURCE` pointing at the complete prior release extraction; generated pages are already bundled, so production does not run it. Book generator needs `python-docx`, `beautifulsoup4` and the generated pages, `python prepare_book.py OUTPUT_DIRECTORY ORIGINAL_RELEASE_DIRECTORY`. Contact details come from the owner; the assistant is not the owner. The Kaggle link is owner-supplied and was not independently opened in this verification.
