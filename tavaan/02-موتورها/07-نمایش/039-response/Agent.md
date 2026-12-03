# Agent.md — پاسخ (Response)

> **شناسه:** DOC-ENG-RESPONSE-AGENT · **جزء:** پاسخ (Response) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پاسخ (Response)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.response`
- **پیشوند DOC:** `DOC-ENG-RESPONSE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ResponseContract`)
- **گروه/لایه/فاز:** presentation / 2 / 510
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-RESPONSE-01`, `DOC-ENG-RESPONSE-02`, `DOC-ENG-RESPONSE-03`, `DOC-ENG-RESPONSE-04`, `DOC-ENG-RESPONSE-05`, `DOC-ENG-RESPONSE-06`, `DOC-ENG-RESPONSE-07`, `DOC-ENG-RESPONSE-08`, `DOC-ENG-RESPONSE-09`, `DOC-ENG-RESPONSE-10`, `DOC-ENG-RESPONSE-11`, `DOC-ENG-RESPONSE-12`, `DOC-ENG-RESPONSE-13`, `DOC-ENG-RESPONSE-14`, `DOC-ENG-RESPONSE-15`, `DOC-ENG-RESPONSE-16`, `DOC-ENG-RESPONSE-17`، و `DOC-ENG-RESPONSE-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.response` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.response",
  "name": "Response",
  "persian_name": "پاسخ",
  "number": 39,
  "layer": 2,
  "phase": 510,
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
