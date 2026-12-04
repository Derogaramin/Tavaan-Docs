# Agent.md — هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)

> **شناسه:** DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.role-and-level-coordinator`
- **پیشوند DOC:** `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RoleAndLevelCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 910
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-01`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-02`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-03`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-04`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-05`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-06`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-07`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-08`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-09`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-10`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-11`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-12`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-13`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-14`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-15`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-16`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-17`، و `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 25 — RBAC (کنترل دسترسی مبتنی بر نقش)، موتور 24 — Auth (احراز هویت)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.role-and-level-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.role-and-level-coordinator",
  "name": "Role & Level Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ نقش و سطح",
  "number": 46,
  "layer": 3,
  "phase": 910,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.rbac",
    "engine.auth"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.


---


<!-- A5-DEEPEN -->

---
## شناسایی کامل

این بلوک منبع حقیقت ایجنت برای تصمیم‌گیری خودکار است؛ هر ابزار خودکارسازی باید از همین مقدارها بخواند.

| ویژگی | مقدار |
|---|---|
| نام فارسی | `هماهنگ‌کنندهٔ نقش و سطح` |
| نام لاتین | `هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)` |
| نوع | `جزء` |
| شناسهٔ مانیفست | `engine.role-and-level-coordinator` |
| پیشوند DOC | `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-` |
| قرارداد رسمی | `EngineContract` |
| گروه | `orchestration` |
| لایه | `3` |
| فاز | `910` |
| پروفایل | `shared، full` |
| بقا | `vital` (`حیاتی`) |
| قابل جابجایی | `false` |
| وابستگی‌ها | `engine.rbac`، `engine.auth` |
## مرز تصمیم‌گیری ایجنت

ایجنت فقط در محدودهٔ زیر تصمیم می‌گیرد؛ هر تصمیم خارج از این مرز نامعتبر است و باید ابتدا مستند تکمیل شود.

۱. انتخاب نام متد و ثابت: فقط از قرارداد رسمی، نه اختراع نام.
۲. ترتیب بوت و تراکنش: فقط طبق مانیفست و جنبهٔ ۰۳.
۳. مدیریت خطا: فقط طبق جنبهٔ ۱۱؛ هیچ خطای خاموش مجاز نیست.
۴. پیکربندی: فقط کلیدهای جنبهٔ ۰۶؛ افزودن کلید نیازمند مستندسازی است.
۵. اعتبارسنجی ورودی: همیشه پیش از ورود به منطق اصلی.
۶. تست: پوشش ≥ ۹۰٪ با مجموعهٔ تست در جنبهٔ ۱۲.
## خطاهای رایج ایجنت

این فهرست بر اساس تجربهٔ بازبینی کد تهیه شده و ایجنت باید پیش از ادغام آن‌ها را بررسی کند.

۱. اختراع متد خارج از قرارداد و فراخوانی آن در لایهٔ بالاتر.
۲. استفاده از `new` برای وابستگی به‌جای تزریق از کانتینر.
۳. ذخیرهٔ state در `static` mutable.
۴. پرتاب `\Exception` عمومی به‌جای استثنای اختصاصی جنبهٔ ۱۱.
۵. فرض کردن پروفایل فعال بدون بررسی مانیفست.
۶. نادیده گرفتن `declare(strict_types=1);` در فایل جدید.
۷. اضافه کردن وابستگی Composer خارجی بدون ADR.
۸. نگارش تست وابسته به زمان/شبکه واقعی به‌جای double.
## رفتار انتظری از ایجنت (گسترده)

این فهرست رفتار انتظری را با جزئیات تکمیل می‌کند.

۱. ابتدا README و سپس Agent.md (همین فایل) را بخواند.
۲. مانیفست JSON را به‌عنوان منبع حقیقت بپذیرد.
۳. قرارداد رسمی را با امضای دقیق و `declare(strict_types=1);` پیاده کند.
۴. رفتار را دقیقاً طبق جنبهٔ ۰۵ پیاده کند؛ تفسیر شخصی مجاز نیست.
۵. پیکربندی را فقط از کلیدهای جنبهٔ ۰۶ بخواند.
۶. خطاها را طبق جنبهٔ ۱۱ پرتاب و مهار کند.
۷. امنیت را طبق جنبهٔ ۰۹ و مدل STRIDE اعمال کند.
۸. تست‌ها را طبق جنبهٔ ۱۲ با پوشش ≥ ۹۰٪ بنویسد.
۹. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۱۰. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
۱۱. در صورت تعارض متن‌ها، اولویت با جنبهٔ تخصصی است.
## چک‌لیست پیش از ادغام

- [ ] قرارداد `EngineContract` پیاده و تست شده.
- [ ] مانیفست `engine.role-and-level-coordinator` معتبر است.
- [ ] چرخهٔ عمر register/boot/shutdown کامل است.
- [ ] بقای `vital` طبق ADR-014 پیاده شده.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] هیچ وابستگی خارجی اضافه نشده.
- [ ] تمام فایل‌ها strict_types دارند.
- [ ] هیچ state سراسری mutable نیست.
- [ ] چک‌لیست جنبهٔ ۱۴ تأیید شده.
- [ ] این پوشه مستقل و قابل‌استخراج است.
