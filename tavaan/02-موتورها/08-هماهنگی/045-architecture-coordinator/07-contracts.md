# 7. قراردادها — هماهنگ‌کنندهٔ معماری

> **شناسه:** DOC-ENG-ARCHITECTURE-COORDINATOR-07 · **جزء:** هماهنگ‌کنندهٔ معماری (Architecture Coordinator) · **جنبه:** قراردادها


---

## قرارداد کامل PHP با متدهای جانبی

بلوک زیر، قرارداد رسمی هماهنگ‌کنندهٔ معماری را با متدهای چرخهٔ عمر و متدهای جانبی (سلامت، پیکربندی، تشخیص) به‌صورت یکجا نشان می‌دهد. همهٔ متدها در فضاینام `Engine` تعریف می‌شوند و از `EngineContract` پایه ارث می‌برند. جداسازی به چهار اینترفیس کوچک (ISP) امکان پیاده‌سازی انتخابی را فراهم می‌کند.

```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * چرخهٔ عمر رسمی ArchitectureCoordinator: ترتیب قطعی register → boot → عملیات → shutdown.
 * اینترفیس قرارداد برای همهٔ پیاده‌سازی‌های ArchitectureCoordinator الزامی است.
 */
interface ArchitectureCoordinatorLifecycleContract
{
    public const STATE_NEW        = 'new';
    public const STATE_REGISTERED = 'registered';
    public const STATE_BOOTED     = 'booted';
    public const STATE_SHUTDOWN   = 'shutdown';

    /** انتقال به Registered؛ ایدیومپتنت؛ فقط یک‌بار اثرگذار. */
    public function register(): void;

    /** انتقال از Registered به Booted؛ منابع دائمی آماده می‌شوند. */
    public function boot(): void;

    /** انتقال از Booted به Shutdown؛ منابع آزاد می‌شوند. */
    public function shutdown(): void;

    /** وضعیت فعلی چرخهٔ عمر را برمی‌گرداند. */
    public function state(): string;
}
```


```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * قرارداد سلامت (ISP — فقط خواندنی) برای ArchitectureCoordinator.
 * در حالت بقا و در پروب‌های Health Coordinator استفاده می‌شود.
 */
interface ArchitectureCoordinatorHealthContract
{
    /** آیا ArchitectureCoordinator فعال و سالم است؟ */
    public function isHealthy(): bool;

    /** فهرست بررسی‌های جزئی با نتیجهٔ بولی. */
    public function healthChecks(): array;

    /** آخرین خطای ثبت‌شده یا null. */
    public function lastError(): ?string;
}
```


```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * قرارداد پیکربندی (ISP — فقط نوشتنی/خواندنی) برای ArchitectureCoordinator.
 * اعتبارسنجی مقادیر پیش از boot را تضمین می‌کند.
 */
interface ArchitectureCoordinatorConfigurationContract
{
    /** اعتبارسنجی کلید‌های پیکربندی قبل از boot. */
    public function validate(array $config): array;

    /** بازگرداندن کلیدهای پشتیبانی‌شده با پیش‌فرض. */
    public function schema(): array;
}
```


```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * قرارداد تشخیص (Diagnostics) برای ArchitectureCoordinator.
 * فقط در محیط توسعه/دیباگ فعال می‌شود؛ در تولید خاموش.
 */
interface ArchitectureCoordinatorDiagnosticsContract
{
    /** عکس‌فوری وضعیت داخلی (state snapshot) برای دیباگ. */
    public function snapshot(): array;

    /** فهرست رویدادهای داخلی اخیر. */
    public function recentEvents(int $limit = 50): array;
}
```


پیاده‌سازی اصلی هماهنگ‌کنندهٔ معماری باید حداقل `ArchitectureCoordinatorLifecycleContract` و `ArchitectureCoordinatorHealthContract` را ارضا کند؛ `ArchitectureCoordinatorConfigurationContract` و `ArchitectureCoordinatorDiagnosticsContract` اختیاری‌اند ولی برای محیط تولید توصیه می‌شوند. هیچ متدی نباید مقدار `mixed` بدون تایین هدف برگرداند؛ تایپ‌های بازگشتی دقیق (array, bool, string, ?string) الزامی‌اند.


## جدول مشخصات هر متد (پیش‌شرط / پس‌شرط / استثنا / ایدیومپتنسی)

جدول زیر هر متد قرارداد هماهنگ‌کنندهٔ معماری را با چهار بُعد قطعی می‌کند: پیش‌شرط (حالت لازم پیش از فراخوانی)، پس‌شرط (تضمین پس از اجرا)، استثنا (شرایط و نوع) و ایدیومپتنسی (امن بودن فراخوانی مجدد). این مشخصات در زمان تست واحد به‌عنوان امضای رفتاری بررسی می‌شوند.

| متد | پیش‌شرط | پس‌شرط | استثنا | ایدیومپتنسی |
|---|---|---|---|---|
| `ArchitectureCoordinator::register()` | state=New | state=Registered؛ قرارداد در Container بسته شود | `EngineStateException` اگر state نادرست | بله — فراخوانی مجدد no-op |
| `ArchitectureCoordinator::boot()` | state=Registered | state=Booted؛ منابع دائمی آماده | `EngineStateException`؛ `ConfigurationException` | خیر — در Booted مجدد خطا |
| `ArchitectureCoordinator::shutdown()` | state=Booted | state=Shutdown؛ منابع آزاد | `EngineStateException` اگر در Shutdown | بله — فراخوانی مجدد no-op |
| `ArchitectureCoordinator::state()` | همیشه | یکی از ثابت‌های STATE_* | — | بله |
| `ArchitectureCoordinator::isHealthy()` | state=Booted | bool پایدار در پنجرهٔ زمانی کوتاه | — | بله |
| `ArchitectureCoordinator::healthChecks()` | state=Booted | array<string,bool> | — | بله |
| `ArchitectureCoordinator::lastError()` | همیشه | ?string (آخرین خطا یا null) | — | بله |
| `ArchitectureCoordinator::validate($config)` | همیشه | array کلیدهای معتبر | `ConfigurationException` در کلید نامعتبر | بله |
| `ArchitectureCoordinator::schema()` | همیشه | array کلید→پیش‌فرض | — | بله |
| `ArchitectureCoordinator::snapshot()` | state=Booted | array state snapshot | — | بله |
| `ArchitectureCoordinator::recentEvents($n)` | state=Booted | array آخرین رویدادها | — | بله |


## قراردادهای جانبی (ISP — Interface Segregation)

جداسازی رابط برای هماهنگ‌کنندهٔ معماری به این دلیل انجام می‌شود: فراخواننده‌های گوناگون فقط به بُعدی از قرارداد نیاز دارند. Health Coordinator فقط `HealthContract` را می‌بیند، Config Loader فقط `ConfigurationContract`، و دیباگر فقط `DiagnosticsContract`. این جداسازی از وابستگی به قرارداد حجیم جلوگیری می‌کند و جایگزینی پیاده‌سازی را ایمن می‌سازد.

| قرارداد جانبی | فضاینام | هدف | اجباری |
|---|---|---|---|
| `ArchitectureCoordinatorLifecycleContract` | `Engine` | چرخهٔ عمر رسمی | بله |
| `ArchitectureCoordinatorHealthContract` | `Engine` | probe سلامت در حالت بقا | بله |
| `ArchitectureCoordinatorConfigurationContract` | `Engine` | اعتبارسنجی پیکربندی | خیر (توصیه‌شده) |
| `ArchitectureCoordinatorDiagnosticsContract` | `Engine` | فقط در توسعه/دیباگ | خیر |

قاعدهٔ ISP: هیچ اینترفیس جانبی نباید بیش از پنج متد داشته باشد؛ اگر فراتر رفت، باید به قرارداد کوچک‌تر شکسته شود. همهٔ قراردادهای جانبی باید در همان فضاینام تعریف شوند تا کشف آن‌ها با autoload یکپارچه باشد.


## سیاست نسخه‌بندی و پایداری

قرارداد هماهنگ‌کنندهٔ معماری از SemVer پیروی می‌کند با پایداری قطعی برای نسخه‌های پایدار (major.minor.patch). نسخهٔ قرارداد در مانیفست (جنبهٔ ۱۷) و در ثابت `VERSION` داخل اینترفیس ثبت می‌شود.

| تغییر | نوع | الزام |
|---|---|---|
| افزودن متد جدید (پیش‌فرض نه) | minor | ADR خلاصه |
| حذف یا تغییر امضای متد | major (breaking) | ADR کامل + نسخهٔ جدید |
| تغییر رفتار بدون تغییر امضا | patch (اگر رفع باگ) | تست رگرسیون |
| تغییر ثابت‌های STATE_* | major | ADR + migration |

قاعدهٔ پایداری: هر نسخهٔ پایدار حداقل ۱۲ ماه پشتیبانی دریافت می‌کند. تغییر breaking فقط در نسخهٔ major بعدی و با پنجرهٔ منسوخی (deprecation window) حداقل دو نسخهٔ minor اعمال می‌شود. Deprecation Guard (لایهٔ ۱) در زمان بوت، استفاده از قرارداد منسوخ را هشدار می‌دهد.

```php
<?php
declare(strict_types=1);

namespace Engine;

interface ArchitectureCoordinatorVersioningContract
{
    public const VERSION = '1.0.0';
    public const STABILITY = 'stable';  // stable | beta | experimental
    public const DEPRECATED_SINCE = null; // نسخه یا null
    public function contractVersion(): string;
}
```


## ماتریس swappable

ماتریس زیر، تعویض‌پذیری هماهنگ‌کنندهٔ معماری را قطعی می‌کند. این موتور در گروه «—» قرار دارد و وضعیت تعویض آن «ثابت / نامطبق» است با حداقل «1» پیاده‌سازی.

| بُعد | مقدار | معنی |
|---|---|---|
| swappable | `n/a` | آیا پیاده‌سازی جایگزین مجاز است |
| min_implementations | `1` | حداقل تعداد پیاده‌سازی برای پذیرش |
| survival | `non-vital` (غیرحیاتی) | رفتار در حالت بقا |
| stability | `stable` | سطح پایداری قرارداد |
| port | `EngineContract` | رابط انتزاعی که پیاده‌سازی‌ها از آن تبعیت می‌کنند |

اگر `n/a` برابر `swappable` باشد، حداقل `1` پیاده‌سازی مستقل باید موجود باشد و هر دو باید همان نسخهٔ قرارداد را ارضا کنند؛ Coordinator سرویس در زمان فعال‌سازی پیاده‌سازی پیش‌فرض را بر اساس پروفایل و ماتریس سازگاری انتخاب می‌کند. اگر `fixed` باشد، جایگزینی فقط با ADR رسمی مجاز است (مانند ErrorHandler و Container). هیچ پیاده‌سازی جایگزین نباید قرارداد جانبی را نقض کند؛ تست سازگاری قرارداد (Contract Test) برای همهٔ پیاده‌سازی‌ها الزامی است.

ارجاع قطعی: شناسهٔ مستند `DOC-ENG-ARCHITECTURE-COORDINATOR-07`. هر تغییری در این قرارداد باید با جنبهٔ ۰۳ (معماری) و جنبهٔ ۱۷ (مانیفست) هم‌خوان نگه‌داری شود.


> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

قرارداد رسمی و جانبی این موتور را با امضای PHP و نسخه‌بندی قطعی می‌کند.

## قرارداد رسمی

```php
<?php
declare(strict_types=1);

namespace Engine;

interface ArchitectureCoordinatorContract extends EngineContract
{
    public function register(): void;
    public function boot(): void;
    public function shutdown(): void;
    public function isHealthy(): bool;
}
```

## توضیح قرارداد

پیاده‌سازی `EngineContract` با چرخهٔ `register` / `boot` / `shutdown`. قرارداد اختصاصی این موتور `Engine\\ArchitectureCoordinatorContract` نام دارد و در `Contracts/` هر بسته قرار می‌گیرد. هر قرارداد کوچک و تخصصی است (Interface Segregation) و پیاده‌سازی‌های جایگزین آن با رعایت `swappable`/`fixed` در…

## متدهای قرارداد (مشخصات)

هر متد قرارداد باید این مشخصات را داشته باشد:
۱. **پیش‌شرط**: چه حالتی لازم است (مثلاً state==Booted).
۲. **پس‌شرط**: چه تضمینی پس از اجرا.
۳. **استثنا**: در چه شرایطی کدام استثنا.
۴. **ایدیومپتنسی**: آیا فراخوانی مجدد امن است.

| متد | پیش‌شرط | پس‌شرط | استثنا |
|---|---|---|---|
| register | — | حالت Registered | EngineStateException |
| boot | Registered | حالت Booted | EngineStateException |
| shutdown | Booted | حالت Shutdown | — |

## قراردادهای جانبی

در صورت نیاز به segregation بیشتر (Interface Segregation)، قراردادهای کوچک‌تر (read-only, write-only) باید در همان فضاینام تعریف شوند و در این فایل فهرست گردند.

## نسخه‌بندی قرارداد

- نسخهٔ قرارداد در مانیفست (جنبهٔ ۱۷) ثبت می‌شود.
- تغییر breaking نیازمند ADR و نسخهٔ جدید است.
- پیاده‌سازی‌های جایگزین (swappable) باید همان نسخهٔ قرارداد را ارضا کنند.

## swappable

- swappable: `n/a` (موتورها) / min_implementations: `2` (سرویس‌ها).
- در صورت swappable=true، حداقل دو پیاده‌سازی باید موجود باشد.

## چک‌لیست پذیرش

- [ ] قرارداد رسمی PHP نوشته شده.
- [ ] هر متد پیش/پس‌شرط و استثنای مشخص دارد.
- [ ] قراردادهای جانبی فهرست شده.
- [ ] نسخه‌بندی تعریف شده.
