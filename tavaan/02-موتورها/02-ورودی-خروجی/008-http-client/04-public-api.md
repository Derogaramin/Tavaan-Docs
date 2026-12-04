# 4. API عمومی — کلاینت HTTP

> **شناسه:** DOC-ENG-HTTP-CLIENT-04 · **جزء:** کلاینت HTTP (Http Client) · **جنبه:** API عمومی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

رابط عمومی (Public API) این موتور را با امضای دقیق PHP 8.4 قطعی می‌کند تا فراخواننده دقیقاً بداند چه متدهایی موجودند.

## رابط رسمی

قرارداد رسمی `EngineContract` در فضاینام `Engine\HttpClientContract` قرار می‌گیرد:

```php
<?php
declare(strict_types=1);

namespace Engine;

interface HttpClientContract extends EngineContract
{
    public function register(): void;
    public function boot(): void;
    public function shutdown(): void;
    public function isHealthy(): bool;
}
```

## متدها

| متد | امضا | بازگشت | استثنا |
|---|---|---|---|
| register | `register(): void` | void | `EngineStateException` |
| boot | `boot(): void` | void | `EngineStateException` |
| shutdown | `shutdown(): void` | void | — |
| isHealthy | `isHealthy(): bool` | bool | — |

> برای سرویس‌ها: `resolve()` استثنای `Service\ServiceException` می‌دهد و `isAvailable()` وضعیت آماده‌بودن را برمی‌گرداند.

## قواعد نام‌گذاری

۱. متدهای قرارداد با فعل شروع می‌شوند (register, boot, resolve, is...).
۲. نوع‌دهی کامل (strict types) الزامی است.
۳. هیچ متد public خارج از قرارداد نباشد.

## پایداری API

- این قرارداد نسخه‌بندی می‌شود (جنبهٔ ۰۷).
- افزودن متد مجاز است؛ حذف یا تغییر امضا breaking است و نیاز به ADR دارد.
- رفتار متدها در جنبهٔ ۰۵ قطعی شده است.

## نمونهٔ فراخوانی

```php
<?php
declare(strict_types=1);

use Engine\HttpClientContract;

/** @var Engine\HttpClientContract $obj */
$obj->register();
$obj->boot();
if ($obj->isHealthy()) {
    // عملیات اصلی طبق مسئولیت
}
$obj->shutdown();
```

## چک‌لیست پذیرش

- [ ] رابط PHP با امضای دقیق نوشته شده.
- [ ] هر متد پارامتر/بازگشت/استثنای مشخص دارد.
- [ ] قواعد نام‌گذاری رعایت شده.
- [ ] پایداری API تعریف شده.

<!-- A2-DEEPEN -->

## بسط عمیق: رابط عمومی کلاینت HTTP

این بخش، رابط عمومی را با عمق عملیاتی قطعی می‌کند: قرارداد کامل با همهٔ متدهای چرخهٔ عمر و عملیات اصلی، جدول تفصیلی متدها، قواعد نام‌گذاری، پایداری و نسخه‌بندی SemVer، سیاست منسوخی و نمونه‌های فراخوانی قابل‌اجرا. هدف آن است که پیاده‌ساز و ایجنت بدون ابهام بدانند چه متدی با چه امضا و استثنایی موجود است.

### قرارداد کامل بسط‌یافته

این نسخه از قرارداد، علاوه بر چرخهٔ عمر استاندارد (`register`، `boot`، `shutdown`، `isHealthy`)، عملیات اصلی موتور و متدهای کمکی مرتبط را با امضای دقیق PHP 8.4 قطعی می‌کند. فضاینام `Engine` میزبان قرارداد است و هر پیاده‌سازی باید این امضا را بی‌کاست رعایت کند تا رفتار یکتا بماند. نوع‌دهی کامل (`strict_types=1`) در همهٔ امضاها الزامی است و خروجی‌ها دقیقاً مطابق نوع اعلام‌شده‌اند.

```php
<?php
declare(strict_types=1);

namespace Engine;

interface HttpClientContract extends EngineContract
{
    // چرخهٔ عمر استاندارد موتور
    public function register(): void;
    public function boot(): void;
    public function shutdown(): void;
    public function isHealthy(): bool;

    // عملیات اصلی موتور
    public function request(string $method, string $url, array $options = []): HttpResponse;

    // متدهای کمکی مرتبط
    public function get(string $url, array $options = []): HttpResponse;
    public function post(string $url, mixed $body, array $options = []): HttpResponse;
    public function setTimeout(int $seconds): void;
}
```

این متد عملیات اصلی این جزء است: اجرای درخواست HTTP به نشانی و بازگرداندن پاسخ کامل. فراخواننده باید پیش از فراخوانی، با `isHealthy()` آمادگی موتور را راستی‌آزمایی کند و پس از آن، در صورت نیاز نتایج را در حافظه یا انبارهٔ ماندگار نگه‌دارند. هرگز این متد را پیش از `boot()` یا پس از `shutdown()` فراخوانی نکنید؛ در هر دو حالت استثنای حالت پرتاب می‌شود.

### جدول تفصیلی متدها

جدول زیر هر متد قرارداد را با امضای کامل، فهرست پارامترها، نوع بازگشتی و استثناهای احتمالی قطعی می‌کند. این جدول مرجع عملیاتی فراخواننده است: پیش از فراخوانی هر متد، استثناهای ستون آخر را در بلوک `try/catch` پوشش دهید.

| متد | امضا | پارامترها | بازگشت | استثنا |
|---|---|---|---|---|
| register | `register(): void` | — | void | `EngineStateException` |
| boot | `boot(): void` | — | void | `EngineStateException` |
| shutdown | `shutdown(): void` | — | void | `HttpClientException` |
| isHealthy | `isHealthy(): bool` | — | bool | — |
| request | `request(string $method, string $url, array $options = []): HttpResponse` | string $method, string $url, array $options = [] | HttpResponse | `HttpClientException` |
| get | `get(string $url, array $options = []): HttpResponse` | string $url, array $options = [] | HttpResponse | `HttpClientException` |
| post | `post(string $url, mixed $body, array $options = []): HttpResponse` | string $url, mixed $body, array $options = [] | HttpResponse | `HttpClientException` |
| setTimeout | `setTimeout(int $seconds): void` | int $seconds | void | `HttpClientException` |

### قواعد نام‌گذاری و کنوانسیون‌ها

۱. نام هر متد با فعل آغاز می‌شود (`register`، `boot`، `resolve`، `isHealthy`) تا قصد عملیات از نام آشکار باشد.
۲. نوع‌دهی کامل (`declare(strict_types=1);`) در همهٔ فایل‌های قرارداد و پیاده‌سازی الزامی است؛ نوع بازگشتی هرگز حذف نمی‌شود.
۳. هیچ متد `public` خارج از قرارداد نباشد؛ متدهای داخلی پیاده‌سازی باید `private` یا `protected` باشند.
۴. پارامترها به‌ترتیب اهمیت و از خاص به عام چیده می‌شوند؛ پارامترهای اختیاری همواره پیش‌فرض صریح دارند.
۵. نوع بازگشتی `void` فقط برای متدهای با اثر جانبی و بدون خروجی معنادار به‌کار می‌رود.

### پایداری و نسخه‌بندی SemVer

این قرارداد در چرخهٔ عمر خود از SemVer پیروی می‌کند تا فراخواننده بتواند بدون غافلگیری ارتقا دهد. نسخهٔ فعلی قرارداد در جنبهٔ ۰۷ (قابلیت توسعه) ثبت شده و هر تغییر باید با یک Architectural Decision Record (ADR) همراه باشد.

- **نسخهٔ_major:** تغییر ناسازگار (حذف متد، تغییر امضا، تغییر نوع بازگشتی)؛ نیاز به ADR و مهاجرت فراخواننده.
- **نسخهٔ_minor:** افزودن متد جدید یا گسترش رفتار به‌صورت سازگار؛ فراخوانندهٔ فعلی بدون تغییر کار می‌کند.
- **نسخهٔ_patch:** رفع خطا یا بهبود داخلی بدون تغییر امضا یا رفتار قابل‌مشاهده.

افزودن متد به قرارداد در سطح minor مجاز است؛ حذف یا تغییر امضا همواره breaking محسوب می‌شود و نیازمند major است. رفتار دقیق هر متد در جنبهٔ ۰۵ (رفتار) قطعی شده و این جنبه صرفاً امضا را قطعی می‌کند.

### سیاست منسوخی (Deprecation Policy)

۱. متد منسوخ‌شده با ویژگی `#[Deprecated]` و توضیح جایگزین نشانه‌گذاری می‌شود.
۲. حداقل یک نسخهٔ minor کامل، متد منسو‌شده همراه با جایگزین نگه‌داری می‌شود تا فراخواننده فرصت مهاجرت داشته باشد.
۳. حذف قطعی فقط در نسخهٔ major بعدی مجاز است.
۴. هشدار منسوخی در زمان فراخوانی لاگ می‌شود (سطح `notice`) تا مهاجرت قابل‌ردیابی بماند.

### نمونه‌های فراخوانی

#### نمونهٔ ۱: مسیر نرمال

این نمونه چرخهٔ عمر کامل و عملیات اصلی را در مسیر موفق نشان می‌دهد. پس از `register` و `boot`، با `isHealthy` آمادگی را راستی‌آزمایی می‌کنیم و سپس عملیات اصلی را فراخوانی می‌کنیم. در پایان `shutdown` منابع را آزاد می‌کند.

```php
<?php
declare(strict_types=1);

use Engine\HttpClientContract;

/** @var HttpClientContract $obj */
$obj->register();
$obj->boot();
if ($obj->isHealthy()) {
    $result = $obj->request('sample', 'sample', []);
    // $result اکنون از نوع HttpResponse است
}
$obj->shutdown();
```

#### نمونهٔ ۲: مسیر خطا

این نمونه مسیر شکست را پوشش می‌دهد: پیش از عملیات آمادگی را بررسی می‌کنیم و در صورت بروز استثنای عملیات اصلی، آن را در بلوک `catch` مدیریت و در `finally` همواره `shutdown` را فراخوانی می‌کنیم تا منابع نشت نکند.

```php
<?php
declare(strict_types=1);

use Engine\HttpClientContract;
use Engine\HttpClientException;

/** @var HttpClientContract $obj */
try {
    $obj->boot();
    if (! $obj->isHealthy()) {
        // مسیر ناسازگار: پیکربندی را راستی‌آزمایی کنید
        return;
    }
    $obj->request('sample', 'sample', []);
} catch (HttpClientException $e) {
    // خطای عملیات اصلی طبق جنبهٔ ۱۱
    error_log($e->getMessage());
} finally {
    $obj->shutdown();
}
```

### کنوانسیون نوع‌دهی

۱. هر متد نوع بازگشتی صریح دارد؛ استفاده از `mixed` فقط هنگام واقعی‌بودن چندریختی خروجی مجاز است و باید در مستندات توضیح داده شود.
۲. پارامترهای nullable با پیشوند `?` و پیش‌فرض `null` اعلام می‌شوند؛ مقدار پیش‌فرض `null` بر nullable صریح ترجیح داده می‌شود.
۳. union types (`A|B`) فقط برای خروجی‌های واقعاً چندریخت به‌کار می‌روند و در یک کامنت PHPDoc دلیل ترکیب ذکر می‌شود.
۴. آرایه‌ها با نوع-value یا شکل‌نامه اعلام می‌شوند (مانند `array<string,int>` یا `list<string>`) هرجا که تحلیل‌گر ایستا پشتیبانی کند.
۵. هرگز `void` را با بازگشت مقدار ترکیب نکنید؛ متد با اثر جانبی و بدون خروجی معنادار `void` است.
۶. نوع `bool` فقط برای پرس‌وجوهای قطعی به‌کار می‌رود؛ برای نتیجهٔ چندبخشی از یک شیء نتیجه استفاده کنید.

### نمونهٔ ۳: ادغام با کانتینر تزریق وابستگی

این نمونه استفاده در بستر کانتینر تزریق وابستگی را نشان می‌دهد. نمونه از کانتینر با شناسهٔ قرارداد حل می‌شود و چرخهٔ عمر توسط میزبان مدیریت می‌گردد. این الگو برای ماژول‌ها و سرویس‌های میزبان‌محور توصیه می‌شود، زیرا جایگزینی پیاده‌سازی در زمان اجرا را ممکن می‌کند و وابستگی‌ها به‌صورت قراردادمحور تزریق می‌شوند.

```php
<?php
declare(strict_types=1);

use Engine\HttpClientContract;

/** @var HttpClientContract $obj */
$obj = $container->get(HttpClientContract::class);
$obj->boot();
if ($obj->isHealthy()) {
    $obj->request('sample', 'sample', []);
}
// میزبان در پایان چرخهٔ درخواست، shutdown را فراخوانی می‌کند
```

### قواعد پایداری پیشرفته

- هر تغییر امضا باید با یک ADR همراه و در CHANGELOG نسخه ثبت شود تا فراخواننده قابل‌ردیابی باشد.
- افزودن پارامتر اختیاری با پیش‌فرض سازگار (minor) در نظر گرفته می‌شود اما باید در CHANGELOG ذکر گردد.
- نوع بازگشتی هرگز از concrete به nullable تضعیف نمی‌شود بدون ADR و major.
- متدهای آزمایشی با ویژگی `#[Experimental]` نشانه‌گذاری و در مستندات هشدار داده می‌شوند.
- هیچ متد public بدون قرارداد به فراخواننده بیرونی عرضه نمی‌شود؛ هر API عمومی باید عضو قرارداد باشد.

### چک‌لیست پذیرش (بسط‌شده)

- [ ] قرارداد کامل با همهٔ متدها نوشته شده.
- [ ] جدول تفصیلی متدها با پارامتر/بازگشت/استثنا کامل است.
- [ ] قواعد نام‌گذاری و نوع‌دهی کامل رعایت شده.
- [ ] پایداری SemVer و سیاست منسوخی قطعی شده.
- [ ] حداقل دو نمونهٔ فراخوانی (نرمال و خطا) ارائه شده.
