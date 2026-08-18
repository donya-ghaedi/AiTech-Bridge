# AiBridge Storage API

این پروژه یک API مبتنی بر FastAPI برای ثبت و بازیابی پروفایل‌های دانشجو، استاد، استارتاپ و فایل‌های آپلودشده در SQL Server موجود است. پروژه جدول ایجاد یا اصلاح نمی‌کند و ثبت‌نام، احراز هویت، مدیریت User و مدیریت Role خارج از محدوده آن است.

## پیش‌نیازها

- Python 3.14 (نسخه فعلی سیستم توسعه)
- SQL Server و دیتابیس `AiBridge`
- Microsoft ODBC Driver 17 for SQL Server
- Windows Authentication

## نصب و اجرا در PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

مقدار `DB_SERVER` در `.env` را با نام رایانه یا SQL Server مقصد جایگزین کنید، سپس:

```powershell
uvicorn app.main:app --reload
```

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`
- بررسی اتصال دیتابیس: `http://127.0.0.1:8000/health`

## Endpointها

- `POST /students`، `GET /students` و `GET /students/{id}`
- `POST /professors`، `GET /professors` و `GET /professors/{id}`
- `POST /startups`، `GET /startups` و `GET /startups/{id}`
- `POST /files` برای دریافت `multipart/form-data`
- `GET /files`، `GET /files/{id}` و `GET /files/{id}/download`

در ساخت پروفایل دانشجو یا استاد، وجود User و نقش مربوط بررسی می‌شود. عنوان نقش‌های قابل قبول در `.env` قابل تنظیم است. در آپلود فایل نیز `owner_id` باید شناسه یک User موجود باشد. محدودیت حجم فایل طبق نیاز فعلی اعمال نشده است.

## نکات تحویل به سرور

پوشه تعیین‌شده با `UPLOAD_DIR` باید روی سرور قابل نوشتن و دارای فضای کافی باشد. فایل `.env` و محتوای پوشه uploads در Git ذخیره نمی‌شوند. Swagger در این نسخه عمومی است، چون پروژه هیچ Authentication ندارد؛ اگر API روی اینترنت منتشر می‌شود باید در reverse proxy یا نسخه بعدی احراز هویت/محدودیت شبکه اضافه شود.

## تست

```powershell
python -m pip install -r requirements-dev.txt
pytest
```

جزئیات بررسی دیتابیس و اصلاحات پیشنهادی در [DATABASE_REVIEW.md](DATABASE_REVIEW.md) آمده است.
