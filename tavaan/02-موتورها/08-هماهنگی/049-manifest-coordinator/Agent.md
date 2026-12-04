# Agent.md — هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)

> **شناسه:** DOC-ENG-MANIFEST-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.manifest-coordinator`
- **پیشوند DOC:** `DOC-ENG-MANIFEST-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ManifestCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 940
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-MANIFEST-COORDINATOR-01`, `DOC-ENG-MANIFEST-COORDINATOR-02`, `DOC-ENG-MANIFEST-COORDINATOR-03`, `DOC-ENG-MANIFEST-COORDINATOR-04`, `DOC-ENG-MANIFEST-COORDINATOR-05`, `DOC-ENG-MANIFEST-COORDINATOR-06`, `DOC-ENG-MANIFEST-COORDINATOR-07`, `DOC-ENG-MANIFEST-COORDINATOR-08`, `DOC-ENG-MANIFEST-COORDINATOR-09`, `DOC-ENG-MANIFEST-COORDINATOR-10`, `DOC-ENG-MANIFEST-COORDINATOR-11`, `DOC-ENG-MANIFEST-COORDINATOR-12`, `DOC-ENG-MANIFEST-COORDINATOR-13`, `DOC-ENG-MANIFEST-COORDINATOR-14`, `DOC-ENG-MANIFEST-COORDINATOR-15`, `DOC-ENG-MANIFEST-COORDINATOR-16`, `DOC-ENG-MANIFEST-COORDINATOR-17`، و `DOC-ENG-MANIFEST-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.manifest-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.manifest-coordinator",
  "name": "Manifest Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ مانیفست",
  "number": 49,
  "layer": 3,
  "phase": 940,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.config"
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
| نام فارسی | `هماهنگ‌کنندهٔ مانیفست` |
| نام لاتین | `هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)` |
| نوع | `جزء` |
| شناسهٔ مانیفست | `engine.manifest-coordinator` |
| پیشوند DOC | `DOC-ENG-MANIFEST-COORDINATOR-` |
| قرارداد رسمی | `EngineContract` |
| گروه | `orchestration` |
| لایه | `3` |
| فاز | `940` |
| پروفایل | `shared، full` |
| بقا | `vital` (`حیاتی`) |
| قابل جابجایی | `false` |
| وابستگی‌ها | `engine.file`، `engine.config` |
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
- [ ] مانیفست `engine.manifest-coordinator` معتبر است.
- [ ] چرخهٔ عمر register/boot/shutdown کامل است.
- [ ] بقای `vital` طبق ADR-014 پیاده شده.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] هیچ وابستگی خارجی اضافه نشده.
- [ ] تمام فایل‌ها strict_types دارند.
- [ ] هیچ state سراسری mutable نیست.
- [ ] چک‌لیست جنبهٔ ۱۴ تأیید شده.
- [ ] این پوشه مستقل و قابل‌استخراج است.
