# بررسی ساختار دیتابیس AiBridge

API فعلی دقیقاً با جدول‌های موجود کار می‌کند و هیچ DDL یا Migration اجرا نمی‌کند. موارد زیر پیشنهاد اصلاح دستی برای مسئول دیتابیس هستند:

1. ستون `Users.deleted_at` اکنون `NOT NULL` و بدون default است. برای soft delete بهتر است `NULL` باشد.
2. روی `Student_Profile.user_id` و `Professor_Profile.user_id` Unique Constraint وجود ندارد. API تکرار را کنترل می‌کند، اما Constraint دیتابیس در برابر race condition مطمئن‌تر است.
3. ترکیب `User_Roles(user_id, role_id)` Unique نیست و نقش تکراری قابل ثبت است.
4. `Uploaded_File.owner_id` Foreign Key ندارد. اگر همیشه به `Users.id` اشاره دارد، بهتر است FK شود و نام آن به `user_id` تغییر کند.
5. ستون‌های زمانی `Uploaded_File` از نوع `date` هستند و ساعت را نگه نمی‌دارند. برای ثبت UTC دقیق، `datetime2` مناسب‌تر است.
6. نوع قدیمی `text` در `Startup_profile.description` و `requirements` بهتر است به `nvarchar(max)` تبدیل شود.
7. برای `email`، `phone_number` و `national_id` هیچ Unique Index وجود ندارد. اگر یکتایی بخشی از قوانین ثبت‌نام است باید در دیتابیس اعمال شود.
8. برای جست‌وجو و joinهای پرتکرار روی `Student_Profile.user_id`، `Professor_Profile.user_id`، `User_Roles.user_id`، `User_Roles.role_id` و `Uploaded_File.owner_id` ایندکس مناسب توصیه می‌شود.

اعمال این موارد بر عهده مسئول دیتابیس است و در اجرای API فعلی انجام نمی‌شود.
