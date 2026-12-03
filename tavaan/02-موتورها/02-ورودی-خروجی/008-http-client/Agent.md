# Agent.md — کلاینت HTTP (Http Client)

> **شناسه:** DOC-ENG-HTTP-CLIENT-AGENT · **جزء:** کلاینت HTTP (Http Client) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کلاینت HTTP (Http Client)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.http-client`
- **پیشوند DOC:** `DOC-ENG-HTTP-CLIENT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\HttpClientContract`)
- **گروه/لایه/فاز:** io / 2 / 70
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-HTTP-CLIENT-01`, `DOC-ENG-HTTP-CLIENT-02`, `DOC-ENG-HTTP-CLIENT-03`, `DOC-ENG-HTTP-CLIENT-04`, `DOC-ENG-HTTP-CLIENT-05`, `DOC-ENG-HTTP-CLIENT-06`, `DOC-ENG-HTTP-CLIENT-07`, `DOC-ENG-HTTP-CLIENT-08`, `DOC-ENG-HTTP-CLIENT-09`, `DOC-ENG-HTTP-CLIENT-10`, `DOC-ENG-HTTP-CLIENT-11`, `DOC-ENG-HTTP-CLIENT-12`, `DOC-ENG-HTTP-CLIENT-13`, `DOC-ENG-HTTP-CLIENT-14`, `DOC-ENG-HTTP-CLIENT-15`, `DOC-ENG-HTTP-CLIENT-16`, `DOC-ENG-HTTP-CLIENT-17`، و `DOC-ENG-HTTP-CLIENT-AGENT`.

## وابستگی‌ها

موتور 7 — Stream (جریان)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.http-client` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.http-client",
  "name": "Http Client",
  "persian_name": "کلاینت HTTP",
  "number": 8,
  "layer": 2,
  "phase": 70,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.stream"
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
