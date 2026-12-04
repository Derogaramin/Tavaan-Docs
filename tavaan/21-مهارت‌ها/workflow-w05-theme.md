---
name: theme-creation
description: گردش‌کار ساخت تم نمایشی با قالب‌ها، layout، asset و پشتیبانی RTL.
agent: workflow
---

# مهارت: گردش‌کار: ساخت تم

> **شناسه:** DOC-SKILL-W05 · **نوع:** گردش‌کار · **نام:** `theme-creation`
> > **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

این گردش‌کار ساخت یک تم نمایشی را هدایت می‌کند: تعریف ThemeContract (render/assets/layout/parent)، ساخت قالب‌ها و layout، افزودن assetهای RTL، escaping خروجی در همهٔ قالب‌ها، تست رندر و fallback.

تم‌ها فارسی‌محور و RTL-first هستند (اصل PersianFirst). هر قالب باید خروجی را escape کند تا از XSS جلوگیری شود.

تم می‌تواند از تم پدر ارث ببرد (parent) و assetها را override کند. fallback در صورت نبود قالب، به تم پیش‌فرض است.

**زمان استفاده (trigger):** هنگام نیاز به لایهٔ نمایشی آماده برای یک کاربرد.

## ورودی‌ها

| ورودی | توضیح | منبع / نوع |
|---|---|---|
| `audit_spec` | مشخصات ممیزی تم (۱۷ جنبه). | ۰۱-اجزای-ششگانه/05-تم |
| `theme_contract` | الگوی ThemeContract. | ۰۱-اجزای-ششگانه/05-تم/07-contracts |
| `parent_theme` | تم پدر (در صورت ارث). | کاتالوگ تم‌ها |
| `persianfirst` | اصل PersianFirst و RTL. | ۰۰-مقدمه |
| `depth_standard` | حداقل عمق هر جنبه. | ۰۰-مقدمه/06 §۳ |

## مراحل

**1. مرور ۱۷ جنبهٔ ممیزی تم**
- هر جنبه با عمق §۳.
- دامنهٔ نمایشی در یک جمله.
- RTL-first و PersianFirst.

**2. تعریف ThemeContract**
- render/assets/layout/parent.
- نوع‌دهی کامل.
- ثابت VERSION.

**3. ساخت قالب‌ها و layout**
- قالب‌ها با placeholder نوع‌دهی‌شده.
- layout قابل ارث.
- هیچ منطق سنگین در قالب.

> هر قالب باید خروجی را escape کند.

**4. افزودن assetهای RTL**
- CSS/JS با RTL-first.
- assetها با نسخه cache-busting.
- پشتیبانی LTR به‌عنوان fallback.

**5. escaping خروجی در همهٔ قالب‌ها**
- escape HTML، attr، URL، JS.
- هیچ خروجی raw.
- مرور قالب‌ها برای XSS.

**6. تست رندر و fallback**
- تست رندر هر قالب.
- تست fallback به تم پیش‌فرض.
- تست ارث از تم پدر.

**7. مستندسازی با DOC-THM-***
- ۱۷ جنبه + README + Agent.md.
- DOC ID یکتا.
- ثبت در فهرست تم‌ها و changelog.

```php
declare(strict_types=1);
interface ThemeContract
{
    public const VERSION = '1.0.0';
    public function render(string $template, array $vars): string;
    public function assets(): AssetManifest;
    public function layout(): string;
    public function parent(): ?ThemeContract;
}
```

## خروجی‌ها

| خروجی | توضیح | معیار پذیرش |
|---|---|---|
| `theme_artifact` | تم نمایشی RTL. | Contract + قالب‌ها + layout + asset. |
| `templates` | قالب‌ها با escaping. | هیچ خروجی raw. |
| `assets` | assetهای RTL-first. | cache-busting با نسخه. |
| `tests` | تست رندر و fallback. | ارث و fallback تأیید شده. |
| `docs` | ۱۷ جنبه + README + Agent.md. | DOC-THM-* یکتا. |

## چک‌لیست
- [ ] ۱۷ جنبه با عمق §۳.
- [ ] دامنهٔ نمایشی در یک جمله.
- [ ] RTL-first و PersianFirst.
- [ ] ThemeContract با render/assets/layout/parent.
- [ ] نوع‌دهی کامل.
- [ ] قالب‌ها با placeholder نوع‌دهی‌شده.
- [ ] layout قابل ارث.
- [ ] هیچ منطق سنگین در قالب.
- [ ] escape HTML/attr/URL/JS در همهٔ قالب‌ها.
- [ ] هیچ خروجی raw.
- [ ] assetهای RTL-first با cache-busting.
- [ ] fallback LTR.
- [ ] تست رندر هر قالب.
- [ ] تست fallback به تم پیش‌فرض.
- [ ] تست ارث از تم پدر.
- [ ] ۱۷ جنبه + README + Agent.md با DOC-THM-*.

## ارجاعات
- ۰۱-اجزای-ششگانه/05-تم/
- اصل PersianFirst
- ADR-019 (قالب مدل تهدید: STRIDE — XSS)
- بخش ۰۷-امنیت (escaping)
- ADR-013 (سطح جزئیات یکنواخت)

---

*مستندات Tavaan — نسخهٔ ۱.۰*

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)


---

<!-- A8B-DEEPEN:workflow-w05-theme -->

## بسط تکمیلی — گردش‌کار: ساخت تم

این بسط تکمیلی، ممیزی RTL و pipeline دارایی را می‌افزاید تا تم نمایشی با پشتیبانی کامل راست‌چین و دارایی‌های بهینه ارائه شود.

### مراحل تکمیلی

**۸. ممیزی RTL**

- هر قالب را در حالت RTL بازبینی کن.
- ناهماهنگی RTL را فهرست و اصلاح کن.
- نشانه‌های bidi را در قالب‌ها بررسی کن.

> هیچ قالبی بدون پشتیبانی RTL پذیرفته نمی‌شود.

**۹. pipeline دارایی**

- دارایی‌ها (CSS/JS) را در pipeline بومی‌بUNDLE کن.
- نسخه‌بندی دارایی را با SemVer اعمال کن.
- بهینه‌سازی (minify) را در ساخت اجرا کن.

> هیچ دارایی خامی‌در انتشار سرو نمی‌شود.

### نمونهٔ پیاده‌سازی (typed PHP)

```php
declare(strict_types=1);
final readonly class ThemeManifest
{
    /** @param list<string> $templates @param list<string> $assets */
    public function __construct(
        public string $name,
        public bool $rtlSupport,
        public array $templates,
        public array $assets,
    ) {}
}
```

### ورودی‌های تکمیلی

| ورودی | توضیح | منبع / نوع |
|---|---|---|
| `template_set` | مجموعهٔ قالب‌ها. | ۰۹-نمایش |
| `asset_pipeline` | مشخصات pipeline دارایی. | ۱۷-پایداری-و-امنیت |
| `rtl_audit_spec` | مشخصات ممیزی RTL. | ۱۴-نقش‌ها-و-گردش‌کار |

### خروجی‌های تکمیلی

| خروجی | توضیح | معیار پذیرش |
|---|---|---|
| `theme_manifest` | مانیفست کامل تم. | RTL پشتیبانی می‌شود. |
| `rtl_audit_report` | گزارش ممیزی RTL. | هیچ ناهماهنگی RTL باز نمانده. |
| `asset_bundle` | بستهٔ دارایی بهینه. | هر دارایی نسخه‌دار و بهینه است. |

### چک‌لیست تکمیلی

- [ ] - [ ] ممیزی RTL انجام شده.
- [ ] - [ ] هر قالب RTL را پشتیبانی می‌کند.
- [ ] - [ ] دارایی‌ها در pipeline بسته‌بندی شده.
- [ ] - [ ] بهینه‌سازی در ساخت اجرا شده.
