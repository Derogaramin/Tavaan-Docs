# Agent.md — آپلود (Upload)

> **شناسه:** DOC-ENG-UPLOAD-AGENT · **جزء:** آپلود (Upload) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** آپلود (Upload)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.upload`
- **پیشوند DOC:** `DOC-ENG-UPLOAD-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\UploadContract`)
- **گروه/لایه/فاز:** io / 2 / 110
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-UPLOAD-01`, `DOC-ENG-UPLOAD-02`, `DOC-ENG-UPLOAD-03`, `DOC-ENG-UPLOAD-04`, `DOC-ENG-UPLOAD-05`, `DOC-ENG-UPLOAD-06`, `DOC-ENG-UPLOAD-07`, `DOC-ENG-UPLOAD-08`, `DOC-ENG-UPLOAD-09`, `DOC-ENG-UPLOAD-10`, `DOC-ENG-UPLOAD-11`, `DOC-ENG-UPLOAD-12`, `DOC-ENG-UPLOAD-13`, `DOC-ENG-UPLOAD-14`, `DOC-ENG-UPLOAD-15`, `DOC-ENG-UPLOAD-16`, `DOC-ENG-UPLOAD-17`، و `DOC-ENG-UPLOAD-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 11 — Image (تصویر)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.upload` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.upload",
  "name": "Upload",
  "persian_name": "آپلود",
  "number": 12,
  "layer": 2,
  "phase": 110,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.image"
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
