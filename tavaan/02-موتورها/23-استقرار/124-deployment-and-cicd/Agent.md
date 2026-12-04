# Agent.md — استقرار و CI/CD (Deployment & CI/CD)

> **شناسه:** DOC-ENG-DEPLOYMENT-AND-CICD-AGENT · **جزء:** استقرار و CI/CD (Deployment & CI/CD) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** استقرار و CI/CD (Deployment & CI/CD)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.deployment-and-cicd`
- **پیشوند DOC:** `DOC-ENG-DEPLOYMENT-AND-CICD-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DeploymentAndCicdContract`)
- **گروه/لایه/فاز:** devops / 2 / 1160
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DEPLOYMENT-AND-CICD-01`, `DOC-ENG-DEPLOYMENT-AND-CICD-02`, `DOC-ENG-DEPLOYMENT-AND-CICD-03`, `DOC-ENG-DEPLOYMENT-AND-CICD-04`, `DOC-ENG-DEPLOYMENT-AND-CICD-05`, `DOC-ENG-DEPLOYMENT-AND-CICD-06`, `DOC-ENG-DEPLOYMENT-AND-CICD-07`, `DOC-ENG-DEPLOYMENT-AND-CICD-08`, `DOC-ENG-DEPLOYMENT-AND-CICD-09`, `DOC-ENG-DEPLOYMENT-AND-CICD-10`, `DOC-ENG-DEPLOYMENT-AND-CICD-11`, `DOC-ENG-DEPLOYMENT-AND-CICD-12`, `DOC-ENG-DEPLOYMENT-AND-CICD-13`, `DOC-ENG-DEPLOYMENT-AND-CICD-14`, `DOC-ENG-DEPLOYMENT-AND-CICD-15`, `DOC-ENG-DEPLOYMENT-AND-CICD-16`, `DOC-ENG-DEPLOYMENT-AND-CICD-17`، و `DOC-ENG-DEPLOYMENT-AND-CICD-AGENT`.

## وابستگی‌ها

موتور 76 — CLI (خط فرمان)، موتور 85 — Test Runner (اجراکنندهٔ تست)، موتور 89 — Static Analyzer (تحلیل‌گر ایستا)، موتور 90 — Code Style (سبک کد)

## استثناهای اختصاصی

DeploymentException (Stage/Build/Release/Rollback)؛ CicdException (Pipeline/Gate).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.deployment-and-cicd` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.deployment-and-cicd",
  "name": "Deployment & CI/CD",
  "persian_name": "استقرار و CI/CD",
  "number": 124,
  "layer": 2,
  "phase": 1160,
  "group": "devops",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cli",
    "engine.test-runner",
    "engine.static-analyzer",
    "engine.code-style"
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
| نام فارسی | `استقرار و CI/CD` |
| نام لاتین | `استقرار و CI/CD (Deployment & CI/CD)` |
| نوع | `جزء` |
| شناسهٔ مانیفست | `engine.deployment-and-cicd` |
| پیشوند DOC | `DOC-ENG-DEPLOYMENT-AND-CICD-` |
| قرارداد رسمی | `EngineContract` |
| گروه | `devops` |
| لایه | `2` |
| فاز | `1160` |
| پروفایل | `shared، full` |
| بقا | `non-vital` (`غیرحیاتی`) |
| قابل جابجایی | `false` |
| وابستگی‌ها | `engine.cli`، `engine.test-runner`، `engine.static-analyzer`، `engine.code-style` |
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
- [ ] مانیفست `engine.deployment-and-cicd` معتبر است.
- [ ] چرخهٔ عمر register/boot/shutdown کامل است.
- [ ] بقای `non-vital` طبق ADR-014 پیاده شده.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] هیچ وابستگی خارجی اضافه نشده.
- [ ] تمام فایل‌ها strict_types دارند.
- [ ] هیچ state سراسری mutable نیست.
- [ ] چک‌لیست جنبهٔ ۱۴ تأیید شده.
- [ ] این پوشه مستقل و قابل‌استخراج است.
