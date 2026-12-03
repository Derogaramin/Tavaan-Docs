# Agent.md — درخواست (Request)

> **شناسه:** DOC-ENG-REQUEST-AGENT · **جزء:** درخواست (Request) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** درخواست (Request)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.request`
- **پیشوند DOC:** `DOC-ENG-REQUEST-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RequestContract`)
- **گروه/لایه/فاز:** presentation / 2 / 500
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-REQUEST-01`, `DOC-ENG-REQUEST-02`, `DOC-ENG-REQUEST-03`, `DOC-ENG-REQUEST-04`, `DOC-ENG-REQUEST-05`, `DOC-ENG-REQUEST-06`, `DOC-ENG-REQUEST-07`, `DOC-ENG-REQUEST-08`, `DOC-ENG-REQUEST-09`, `DOC-ENG-REQUEST-10`, `DOC-ENG-REQUEST-11`, `DOC-ENG-REQUEST-12`, `DOC-ENG-REQUEST-13`, `DOC-ENG-REQUEST-14`, `DOC-ENG-REQUEST-15`, `DOC-ENG-REQUEST-16`, `DOC-ENG-REQUEST-17`، و `DOC-ENG-REQUEST-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.request` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.request",
  "name": "Request",
  "persian_name": "درخواست",
  "number": 38,
  "layer": 2,
  "phase": 500,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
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
