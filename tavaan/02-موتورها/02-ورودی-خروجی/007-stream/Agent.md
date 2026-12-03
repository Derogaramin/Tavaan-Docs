# Agent.md — جریان (Stream)

> **شناسه:** DOC-ENG-STREAM-AGENT · **جزء:** جریان (Stream) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** جریان (Stream)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.stream`
- **پیشوند DOC:** `DOC-ENG-STREAM-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\StreamContract`)
- **گروه/لایه/فاز:** io / 1 / 60
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-STREAM-01`, `DOC-ENG-STREAM-02`, `DOC-ENG-STREAM-03`, `DOC-ENG-STREAM-04`, `DOC-ENG-STREAM-05`, `DOC-ENG-STREAM-06`, `DOC-ENG-STREAM-07`, `DOC-ENG-STREAM-08`, `DOC-ENG-STREAM-09`, `DOC-ENG-STREAM-10`, `DOC-ENG-STREAM-11`, `DOC-ENG-STREAM-12`, `DOC-ENG-STREAM-13`, `DOC-ENG-STREAM-14`, `DOC-ENG-STREAM-15`, `DOC-ENG-STREAM-16`, `DOC-ENG-STREAM-17`، و `DOC-ENG-STREAM-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.stream` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.stream",
  "name": "Stream",
  "persian_name": "جریان",
  "number": 7,
  "layer": 1,
  "phase": 60,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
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
