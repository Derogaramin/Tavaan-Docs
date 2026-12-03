# Agent.md — آهنگر ویو (View Composer)

> **شناسه:** DOC-ENG-VIEW-COMPOSER-AGENT · **جزء:** آهنگر ویو (View Composer) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** آهنگر ویو (View Composer)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.view-composer`
- **پیشوند DOC:** `DOC-ENG-VIEW-COMPOSER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ViewComposerContract`)
- **گروه/لایه/فاز:** presentation / 2 / 545
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-VIEW-COMPOSER-01`, `DOC-ENG-VIEW-COMPOSER-02`, `DOC-ENG-VIEW-COMPOSER-03`, `DOC-ENG-VIEW-COMPOSER-04`, `DOC-ENG-VIEW-COMPOSER-05`, `DOC-ENG-VIEW-COMPOSER-06`, `DOC-ENG-VIEW-COMPOSER-07`, `DOC-ENG-VIEW-COMPOSER-08`, `DOC-ENG-VIEW-COMPOSER-09`, `DOC-ENG-VIEW-COMPOSER-10`, `DOC-ENG-VIEW-COMPOSER-11`, `DOC-ENG-VIEW-COMPOSER-12`, `DOC-ENG-VIEW-COMPOSER-13`, `DOC-ENG-VIEW-COMPOSER-14`, `DOC-ENG-VIEW-COMPOSER-15`, `DOC-ENG-VIEW-COMPOSER-16`, `DOC-ENG-VIEW-COMPOSER-17`، و `DOC-ENG-VIEW-COMPOSER-AGENT`.

## وابستگی‌ها

موتور 42 — View (نما)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.view-composer` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.view-composer",
  "name": "View Composer",
  "persian_name": "آهنگر ویو",
  "number": 102,
  "layer": 2,
  "phase": 545,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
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
