# Agent.md — تصویر (Image)

> **شناسه:** DOC-ENG-IMAGE-AGENT · **جزء:** تصویر (Image) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** تصویر (Image)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.image`
- **پیشوند DOC:** `DOC-ENG-IMAGE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ImageContract`)
- **گروه/لایه/فاز:** io / 2 / 100
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-IMAGE-01`, `DOC-ENG-IMAGE-02`, `DOC-ENG-IMAGE-03`, `DOC-ENG-IMAGE-04`, `DOC-ENG-IMAGE-05`, `DOC-ENG-IMAGE-06`, `DOC-ENG-IMAGE-07`, `DOC-ENG-IMAGE-08`, `DOC-ENG-IMAGE-09`, `DOC-ENG-IMAGE-10`, `DOC-ENG-IMAGE-11`, `DOC-ENG-IMAGE-12`, `DOC-ENG-IMAGE-13`, `DOC-ENG-IMAGE-14`, `DOC-ENG-IMAGE-15`, `DOC-ENG-IMAGE-16`, `DOC-ENG-IMAGE-17`، و `DOC-ENG-IMAGE-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.image` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.image",
  "name": "Image",
  "persian_name": "تصویر",
  "number": 11,
  "layer": 2,
  "phase": 100,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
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
