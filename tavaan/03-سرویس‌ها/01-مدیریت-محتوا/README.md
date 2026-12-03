# نمای کلی ممیزی — سرویس مدیریت محتوا (Content Management Service)

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-00 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

فراهم‌کردن سرویس مشترک برای چرخهٔ حیات محتوا: تعریف انواع پست سفارشی، طبقه‌بندی، برچسب‌گذاری، وضعیت انتشار و اتصال به ویرایشگر محتوا. منطق تکرار مدیریت محتوا را در ماژول‌های Blog، CMS و News حذف می‌کند.

## قرارداد

`ContentManagementContract` · شناسهٔ مانیفست: `service.content-management` · گروه: `content` · لایه: `` · پروفایل: `shared و full` · بقا: `غیرحیاتی`

## وابستگی‌ها

View(42)، Asset(44)، Validator(117)، ORM Core(105)، Repository(18)

## مانیفست

```json
{
  "id": "service.content-management",
  "name": "Content Management Service",
  "persian_name": "سرویس مدیریت محتوا",
  "contract": "ContentManagementContract",
  "type": "service",
  "group": "content",
  "profile": [
    "shared",
    "full"
  ],
  "depends_on": [
    "view",
    "asset",
    "validator",
    "orm-core",
    "repository"
  ],
  "min_implementations": 2
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-SRV-CONTENT-MANAGEMENT-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-SRV-CONTENT-MANAGEMENT-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-SRV-CONTENT-MANAGEMENT-03`
- [4. API عمومی](04-public-api.md) — `DOC-SRV-CONTENT-MANAGEMENT-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-SRV-CONTENT-MANAGEMENT-05`
- [6. پیکربندی](06-config.md) — `DOC-SRV-CONTENT-MANAGEMENT-06`
- [7. قراردادها](07-contracts.md) — `DOC-SRV-CONTENT-MANAGEMENT-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-SRV-CONTENT-MANAGEMENT-08`
- [9. امنیت](09-security.md) — `DOC-SRV-CONTENT-MANAGEMENT-09`
- [10. عملکرد](10-performance.md) — `DOC-SRV-CONTENT-MANAGEMENT-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-SRV-CONTENT-MANAGEMENT-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-SRV-CONTENT-MANAGEMENT-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-SRV-CONTENT-MANAGEMENT-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-SRV-CONTENT-MANAGEMENT-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-SRV-CONTENT-MANAGEMENT-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-SRV-CONTENT-MANAGEMENT-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-SRV-CONTENT-MANAGEMENT-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-SRV-CONTENT-MANAGEMENT-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
