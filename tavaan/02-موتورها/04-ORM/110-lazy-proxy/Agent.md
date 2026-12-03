# Agent.md — پراکسی تنبل (Lazy Proxy)

> **شناسه:** DOC-ENG-LAZY-PROXY-AGENT · **جزء:** پراکسی تنبل (Lazy Proxy) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پراکسی تنبل (Lazy Proxy)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.lazy-proxy`
- **پیشوند DOC:** `DOC-ENG-LAZY-PROXY-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\LazyProxyContract`)
- **گروه/لایه/فاز:** orm / 2 / 320
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-LAZY-PROXY-01`, `DOC-ENG-LAZY-PROXY-02`, `DOC-ENG-LAZY-PROXY-03`, `DOC-ENG-LAZY-PROXY-04`, `DOC-ENG-LAZY-PROXY-05`, `DOC-ENG-LAZY-PROXY-06`, `DOC-ENG-LAZY-PROXY-07`, `DOC-ENG-LAZY-PROXY-08`, `DOC-ENG-LAZY-PROXY-09`, `DOC-ENG-LAZY-PROXY-10`, `DOC-ENG-LAZY-PROXY-11`, `DOC-ENG-LAZY-PROXY-12`, `DOC-ENG-LAZY-PROXY-13`, `DOC-ENG-LAZY-PROXY-14`, `DOC-ENG-LAZY-PROXY-15`, `DOC-ENG-LAZY-PROXY-16`, `DOC-ENG-LAZY-PROXY-17`، و `DOC-ENG-LAZY-PROXY-AGENT`.

## وابستگی‌ها

موتور 109 — Relationship Manager (مدیر رابطه)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.lazy-proxy` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.lazy-proxy",
  "name": "Lazy Proxy",
  "persian_name": "پراکسی تنبل",
  "number": 110,
  "layer": 2,
  "phase": 320,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.relationship-manager"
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
