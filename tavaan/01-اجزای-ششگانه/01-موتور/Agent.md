# Agent.md — موتور (Engine)

> **شناسه:** DOC-ENG-AGENT · **جزء:** موتور (Engine) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی موتور است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** موتور (Engine)
- **پیشوند شناسه:** `DOC-ENG-`
- **قرارداد:** `EngineContract` (`register / boot / shutdown`)
- **لایه:** ۰ تا ۵ (فنی)

## شناسه‌های جنبه‌ای

`DOC-ENG-01`, `DOC-ENG-02`, `DOC-ENG-03`, `DOC-ENG-04`, `DOC-ENG-05`, `DOC-ENG-06`, `DOC-ENG-07`, `DOC-ENG-08`, `DOC-ENG-09`, `DOC-ENG-10`, `DOC-ENG-11`, `DOC-ENG-12`, `DOC-ENG-13`, `DOC-ENG-14`, `DOC-ENG-15`, `DOC-ENG-16`, `DOC-ENG-17`، و `DOC-ENG-AGENT` (این فایل).

## قواعد کلیدی برای ایجنت

۱. موتورها منطق کسب‌وکار ندارند و فقط یک مسئولیت فنی انجام می‌دهند؛ توابع کمکی هم در قالب موتور تعریف می‌شوند تا هیچ کد بی‌صاحب نباشد.
۲. هر موتور باید تست و مستندات درون‌بسته داشته باشد.
۳. مرز: موتور به‌هیچ‌وجه منطق دامنه یا کسب‌وکار ندارد و به موتور دیگر فقط از طریق Container و قرارداد دسترسی می‌یابد.

## نمونه‌ها

AutoloaderEngine، ContainerEngine، RouterEngine، ORM Core

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد ✓، Provider ✓، مانیفست engine.json ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، مستندات ✓، benchmark ✓، و ارزیابی امنیتی در ماتریس تهدید ✓.

## خلاصهٔ ماشین‌خوان

```yaml
component: eng
name_fa: موتور
name_en: Engine
contract: EngineContract
  type: engine
  layer: 0-5
  profile: shared|swappable|fixed
  contract: EngineContract
  lifecycle: ['register', 'boot', 'shutdown']
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی یک موتور، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند.
