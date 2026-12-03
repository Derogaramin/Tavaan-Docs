# Agent.md — میان‌افزار (Middleware)

> **شناسه:** DOC-ENG-MIDDLEWARE-AGENT · **جزء:** میان‌افزار (Middleware) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** میان‌افزار (Middleware)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.middleware`
- **پیشوند DOC:** `DOC-ENG-MIDDLEWARE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\MiddlewareContract`)
- **گروه/لایه/فاز:** presentation / 2 / 520
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-MIDDLEWARE-01`, `DOC-ENG-MIDDLEWARE-02`, `DOC-ENG-MIDDLEWARE-03`, `DOC-ENG-MIDDLEWARE-04`, `DOC-ENG-MIDDLEWARE-05`, `DOC-ENG-MIDDLEWARE-06`, `DOC-ENG-MIDDLEWARE-07`, `DOC-ENG-MIDDLEWARE-08`, `DOC-ENG-MIDDLEWARE-09`, `DOC-ENG-MIDDLEWARE-10`, `DOC-ENG-MIDDLEWARE-11`, `DOC-ENG-MIDDLEWARE-12`, `DOC-ENG-MIDDLEWARE-13`, `DOC-ENG-MIDDLEWARE-14`, `DOC-ENG-MIDDLEWARE-15`, `DOC-ENG-MIDDLEWARE-16`, `DOC-ENG-MIDDLEWARE-17`، و `DOC-ENG-MIDDLEWARE-AGENT`.

## وابستگی‌ها

موتور 38 — Request (درخواست)، موتور 39 — Response (پاسخ)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.middleware` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.middleware",
  "name": "Middleware",
  "persian_name": "میان‌افزار",
  "number": 40,
  "layer": 2,
  "phase": 520,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request",
    "engine.response"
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
