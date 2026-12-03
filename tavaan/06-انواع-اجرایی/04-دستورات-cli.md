# دستورات CLI

## دستورات پایه (CLI engine ۷۶)

`install`، `enable`/`disable`، `migrate`/`rollback`، `health`، `security:scan`، `manifest:validate`، `layer:check`، `event:trace` (حالت توسعه)، `debug:profile` (حالت توسعه)، `quality:analyze` (جایگزین PHPStan)، `quality:fix` (جایگزین PHP CS Fixer)، `test:run` (جایگزین PHPUnit)، `api:docs`، `admin:generate`، `media:optimize`.

## دستور استقرار (Deployment engine ۱۲۴)

`deploy` — اجرای جریان: `quality:analyze → test:run → build → stage → release` با rollback خودکار.

## جداسازی دستورات (ADR-006)

Deployment فقط دستور `deploy` را اضافه می‌کند و `test:run`/`quality:analyze` از CLI به ارث برده و در جریان deploy فراخوانی می‌شوند، تا دوگانگی دستور پدید نیاید.

---

*مستندات Tavaan — نسخهٔ ۱.۰*

## الزامات و قواعد (انواع اجرایی)

1. هر نوع اجرایی (HTTP/CLI/Worker) باید چرخهٔ عمر مشخص داشته باشد.
2. هیچ منطق دامنه‌ای نباید در لایهٔ اجرایی باشد.
3. تبدیل بین انواع اجرایی باید از طریق قرارداد مشترک ممکن باشد.
4. دستورات CLI باید قابل‌کشف و دارای راهنما باشند.

## چک‌لیست پذیرش

- [ ] چرخهٔ عمر هر نوع اجرایی مستند شده.
- [ ] مرز لایهٔ اجرایی رعایت شده.
- [ ] دستورات CLI دارای help هستند.

## ارجاعات متقابل

انواع اجرایی و بقا: [۰۸-پایداری-و-بازیابی](../08-پایداری-و-بازیابی/00-فهرست.md)


---

## چرخهٔ عمر قطعی دستورات CLI
چرخهٔ عمر هر نوع اجرایی باید چهار مرحله داشته باشد: `list → discover → dispatch → terminate`. هر مرحله یک state قطعی تولید می‌کند و انتقال‌های نامعتبر با `EngineStateException` رد می‌شوند.

دستورات پایه (CLI engine ۷۶): install، enable/disable، migrate/rollback، health، security:scan، manifest:validate، layer:check، event:trace (توسعه)، debug:profile (توسعه)، quality:analyze، quality:fix، test:run، api:docs، admin:generate، media:optimize. دستور استقرار: deploy.

| مرحله | state | ورودی | خروجی | خطای محتمل |
|---|---|---|---|---|
| bootstrap | New→Registered | manifest | Container آماده | ManifestException |
| boot | Registered→Booted | depends_on | منابع آماده | EngineStateException |
| handle | Booted | request/command/message | response/exit-code/ack | DomainException |
| terminate | Booted→Shutdown | — | منابع آزاد | — |

## قرارداد Runtime مشترک
هر سه نوع اجرایی از یک قرارداد مشترک تبعیت می‌کنند تا تبدیل بین آن‌ها ممکن باشد. این قرارداد تضمین می‌کند که هیچ منطق دامنه‌ای در لایهٔ اجرایی قرار نگیرد.

```php
<?php
declare(strict_types=1);

namespace Runtime;

interface RuntimeContract
{
    public const PROFILE_SHARED = 'shared';
    public const PROFILE_FULL   = 'full';

    public function boot(): void;
    public function handle(object $input): object;
    public function terminate(): void;
    public function profile(): string;
    public function state(): string;
}
```

## چرخهٔ عمر به‌ازای نوع
جدول زیر، تفاوت چرخهٔ عمر هر نوع اجرایی را قطعی می‌کند. در Worker، حلقهٔ `loop` تا دریافت سیگنال terminate ادامه می‌یابد و هر پیام یک زیر-چرخهٔ کامل است.

| نوع | bootstrap | boot | handle | terminate | ماندگاری |
|---|---|---|---|---|---|
| HTTP | هر درخواست (یا FPM) | یک‌بار | request→response | پایان درخواست | بدون state بین درخواست |
| CLI | هر اجرا | یک‌بار | command→exit-code | پایان اجرا | بدون state بین اجرا |
| Worker | یک‌بار شروع | یک‌بار | message→ack (loop) | سیگنال/خطا | state دائمی در loop |

## کشف دستورات CLI
دستورات CLI از طریق کشف خودکار (auto-discovery) پیدا می‌شوند: هر موتور که قرارداد `CliCommandContract` را پیاده کند، در زمان بوت در Registry دستورات ثبت می‌شود. هر دستور باید `name`، `description` و `help` داشته باشد.

```php
<?php
declare(strict_types=1);

namespace Cli;

interface CliCommandContract
{
    public function name(): string;
    public function description(): string;
    public function help(): string;
    public function handle(array $args, array $opts): int;
}
```

| منبع کشف | مکانیزم | اولویت |
|---|---|---|
| موتورهای داخلی | CliCommandContract | زیاد |
| پلاگین‌ها | CliCommandContract در manifest | متوسط |
| اسکریپت کاربر | پوشهٔ commands/ | کم |

جداسازی دستورات طبق ADR-006: Deployment فقط دستور `deploy` را اضافه می‌کند و `test:run`/`quality:analyze` از CLI به ارث برده می‌شوند تا دوگانگی پدید نیاید.

## رفتار در خطا به‌ازای نوع
هر نوع اجرایی رفتار قطعی در برابر خطا دارد. رفتارهای زیر بر اساس ADR-020 قطعی شده‌اند.

| منبع خطا | HTTP | CLI | Worker |
|---|---|---|---|
| پایگاه داده | retry محدود → fallback → ۵۰۳ | توقف با کد | تأخیر + retry |
| شبکه | timeout → fallback → ۵۰۲ | گزارش و توقف | retry + dead-letter |
| اعتبارسنجی | ۴۲۲ با ErrorBag | گزارش و توقف | dead-letter |
| امنیت | مسدودسازی + ۴۰۳ | توقف + Audit | رد + Audit |
| منابع | فعال‌سازی بقا | توقف پاک | توقف Worker |

## چک‌لیست پذیرش
- [ ] چرخهٔ عمر هر نوع اجرایی مستند شده.
- [ ] قرارداد `RuntimeContract` پیاده شده.
- [ ] دستورات CLI دارای help هستند.
- [ ] رفتار در خطا برای هر نوع قطعی است.
- [ ] هیچ منطق دامنه‌ای در لایهٔ اجرایی نیست.


## پیوست A — فهرست ADRهای حاکم
تصمیمات معماری زیر روی همهٔ مستندات بنیادین این بخش اثر مستقیم دارند. هر تغییر در لایه‌بندی، فاز، گروه، هماهنگ‌کننده، نوع اجرایی یا پایداری باید با ADR مرتبط هم‌خوان باشد و در صورت تعارض، ADR جدید جایگزین شود.

| ADR | موضوع | دامنهٔ اثر |
|---|---|---|
| ADR-002 | لایه‌بندی و وابستگی | لایه‌ها، ماتریس وابستگی |
| ADR-006 | جداسازی دستورات CLI | انواع اجرایی، دستورات |
| ADR-007 | Data Mapper در برابر Active Record | ORM، persistence |
| ADR-008 | حل وابستگی و هم‌پوشانی فازی | فاز بوت‌استرپ |
| ADR-014 | رفتار در حالت بقا | پایداری، survival |
| ADR-015 | پایداری پروفایل‌های اجرایی | پروفایل‌ها، اجزای افزودنی |
| ADR-020 | سیاست خطا و بازیابی | retry، fallback، runtime |

## پیوست B — دستورات ممیزی و اعتبارسنجی
دستورات CLI زیر برای ممیزی هر مستند بنیادین در زمان انتشار اجباری‌اند. هیچ انتشار بدون سبز بودن همهٔ این دستورات مجاز نیست.

| دستور | هدف | خروجی مورد انتظار |
|---|---|---|
| `layer:check` | تطبیق گراف وابستگی با ماتریس لایه | سبز، بدون نقض |
| `manifest:validate` | اعتبارسنجی مانیفست همهٔ اجزا | سبز، بدون تعارض |
| `health` | probe سلامت موتورهای حیاتی | همه vital سبز |
| `security:scan` | اسکن امنیتی پایه | بدون هشدار حیاتی |
| `test:run` | اجرای تست رگرسیون | پوشش ≥ ۹۰٪ |
| `quality:analyze` | تحلیل ایستای کد | بدون خطای سطح بالا |

## پیوست C — ماتریس نقش‌ها و مسئولیت‌ها
جدول زیر، مسئولیت هر نقش نسبت به این مستند بنیادین را قطعی می‌کند. هیچ نقش نباید خارج از محدودهٔ خود تصمیم‌گیری کند و هر تغییر نیازمند تأیید نقدکنندهٔ عملیات است.

| نقش | مسئولیت در این مستند | سطح دسترسی |
|---|---|---|
| security-architect | مرزهای امنیتی و دسترسی | R/W محدود |
| runtime-engineer | چرخهٔ عمر و پروفایل | R/W |
| observability | رصد و ثبت رویداد | R |
| cache-engineer | تعویض‌پذیری کش | R/W کش |
| queue-scheduler | صف و Worker | R/W صف |
| backup-recovery | بقا و بازیابی | R/W |
| ops-recovery-critic | نقد و تأیید رفتار | R + vet |

## پیوست D — قرارداد مبنا EngineContract
همهٔ موتورها و هماهنگ‌کننده‌ها از این قرارداد مبنا ارث می‌برند. این قرارداد حداقل امضای چرخهٔ عمر را قطعی می‌کند و هیچ پیاده‌سازی نباید آن را نقض کند.

```php
<?php
declare(strict_types=1);

namespace Engine;

interface EngineContract
{
    public const STATE_NEW        = 'new';
    public const STATE_REGISTERED = 'registered';
    public const STATE_BOOTED     = 'booted';
    public const STATE_SHUTDOWN   = 'shutdown';

    public function register(): void;
    public function boot(): void;
    public function shutdown(): void;
    public function state(): string;
    public function isHealthy(): bool;
}
```

## پیوست E — چک‌لیست نهایی پذیرش بنیادین
این چک‌لیست برای هر مستند بنیادین پیش از انتشار اجباری است. هر مورد باید با شواهد عینی (خروجی دستور یا تست) تأیید شود.

- [ ] همهٔ ADRهای حاکم در پیوست A رعایت شده‌اند.
- [ ] دستورات ممیزی پیوست B سبز هستند.
- [ ] ماتریس نقش‌ها پیوست C به‌روز است.
- [ ] قرارداد مبنا `EngineContract` بدون نقض پیاده شده.
- [ ] هم‌خوانی لایهٔ Humanized و Machine-readable (جنبهٔ ۱۷) تأیید شده.
- [ ] تغییرات با ADR رسمی ثبت شده‌اند.
- [ ] تست رگرسیون با پوشش ≥ ۹۰٪ سبز است.

هر نقص در این چک‌لیست باید پیش از انتشار رفع گردد؛ هیچ موردی نباید به حالت تعلیق درآید.


---

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)
