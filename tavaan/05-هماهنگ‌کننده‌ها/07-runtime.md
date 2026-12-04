# هماهنگ‌کنندهٔ Runtime (Runtime Coordinator)

> موتور 51 · گروه orchestration · لایهٔ ۳ · فاز 960

## مسئولیت

مدیریت Runtimeهای فعال (HTTP/CLI/Worker)، انتخاب و چرخهٔ حیات.

## قرارداد

`Coordinator\\RuntimeCoordinatorContract` با متدهای کلیدی: `detect, select, boot, handle, terminate, list`.

## معماری‌های ترکیبی که هماهند می‌کند

این Coordinator یک بُعد تخصصی از هماهنگی را مدیریت می‌کند (نقش/رویداد/سرویس/مانیفست/منابع/Runtime) و خود تحت Architecture Coordinator است.

## قواعد

- بدون منطق کسب‌وکار.
- نقض قوانین با خطای صریح گزارش می‌شود.
- خود قابل جایگزینی فقط با ADR (در صورت fixed).

---

*مستندات Tavaan — نسخهٔ ۱.۰*

## الزامات و قواعد (هماهنگ‌کننده‌ها (Coordinator))

1. هر هماهنگ‌کننده باید قرارداد صریح داشته باشد.
2. هماهنگ‌کننده نباید منطق دامنه پیاده‌کند؛ فقط هماهنگی.
3. ترتیب فراخوانی هماهنگ‌کننده‌ها باید قطعی و قابل‌پیش‌بینی باشد.
4. خرابی یک هماهنگ‌کننده نباید کل زنجیره را متوقف کند (در صورت غیرحیاتی).

## چک‌لیست پذیرش

- [ ] قرارداد هماهنگ‌کننده تعریف شده.
- [ ] ترتیب فراخوانی مستند شده.
- [ ] رفتار در خطا قطعی است.

## ارجاعات متقابل

نقش‌ها و گردش‌کار: [۱۴-نقش‌ها-و-گردش‌کار](../14-نقش‌ها-و-گردش‌کار/00-فهرست.md)


---

## قرارداد رسمی هماهنگ‌کنندهٔ Runtime
قرارداد زیر، امضای رسمی هماهنگ‌کنندهٔ Runtime را قطعی می‌کند. همهٔ هماهنگ‌کننده‌ها در لایهٔ ۳ و فاز ۹۰۰–۹۶۰ قرار دارند و تحت Architecture Coordinator هستند. هیچ هماهنگ‌کننده‌ای نباید منطق دامنه پیاده‌کند؛ فقط هماهنگی و اجرای قواعد.

```php
<?php
declare(strict_types=1);

namespace Coordinator;

interface RuntimeCoordinatorContract extends EngineContract
{
    // متدهای کلیدی: select, boot, handle, terminate, shutdown
    public function boot(): void;
    public function shutdown(): void;
    public function isHealthy(): bool;
    public function state(): string;
}
```

پیاده‌سازی Runtime Coordinator باید حداقل چهار متد `boot/shutdown/isHealthy/state` را ارضا کند و در زمان بوت، وضعیت خود را در `CoordinatorRegistry` ثبت نماید. هیچ متد قرارداد نباید بدون تایپ بازگشتی دقیق تعریف شود.

## ترتیب فراخوانی هماهنگ‌کننده‌ها
ترتیب قطعی فراخوانی در زمان بوت به ترتیب فاز است: معماری (۹۰۰) → نقش و سطح (۹۱۰) → رویداد (۹۲۰) → سرویس (۹۳۰) → مانیفست (۹۴۰) → منابع (۹۵۰) → Runtime (۹۶۰). هیچ هماهنگ‌کننده‌ای نمی‌تواند پیش از Architecture Coordinator بوت شود زیرا حل وابستگی لایه/فاز/گروه بر عهدهٔ آن است.

| ترتیب | فاز | Coordinator | وابسته به | حیاتی؟ |
|---|---|---|---|---|
| ۱ | 900 | Architecture | Container | بله |
| ۲ | 910 | Role & Level | Architecture | بله |
| ۳ | 920 | Event | Architecture | خیر |
| ۴ | 930 | Service | Architecture, Manifest | بله |
| ۵ | 940 | Manifest | Architecture | بله |
| ۶ | 950 | Resource | Manifest | خیر |
| ۷ | 960 | Runtime | Service, Resource | بله |

## نمودار توالی بوت هماهنگ‌کننده‌ها (متن)
نمودار زیر، توالی بوت و دروازه‌های هر Coordinator را قطعی می‌کند. هر دروازه پیش از ورود به Coordinator بعدی بررسی می‌شود.

```
Container ready
  → Architecture.boot()      gate: layering/phase graph resolved
  → RoleAndLevel.boot()      gate: roles loaded, levels assigned
  → Event.boot()             gate: dispatcher ready (non-vital)
  → Manifest.boot()          gate: manifests validated, conflicts resolved
  → Service.boot()           gate: services registered, adapters chosen
  → Resource.boot()          gate: resources declared (non-vital)
  → Runtime.boot()           gate: runtime selected, kernel ready
ready
```

## رفتار در خطا
رفتار هر Coordinator در خطا قطعی است. هماهنگ‌کنندهٔ Runtime نباید منطق دامنه پیاده‌کند؛ فقط هماهنگی. اگر غیرحیاتی باشد، خرابی آن کل زنجیره را متوقف نمی‌کند و Coordinator بعدی با هشدار بوت می‌شود. اگر حیاتی باشد، خرابی آن بوت را متوقف و حالت بقا را فعال می‌کند.

| سناریو | رفتار |
|---|---|
| خرابی در boot | EngineStateException + rollback بوت |
| نقض قانون لایه/فاز | خطای صریح با context |
| خرابی غیرحیاتی | هشدار + ادامهٔ زنجیره |
| خرابی حیاتی | توقف کامل بوت + Survival Mode |
| shutdown ناقص | آزادسازی best-effort + گزارش |
| فراخوانی پیش از بوت | EngineStateException |
| فراخوانی پس از shutdown | EngineStateException |

## نقاط یکپارچه‌سازی
هماهنگ‌کنندهٔ Runtime با اجزای زیر یکپارچه می‌شود. هر یکپارچه‌سازی باید از طریق قرارداد رسمی و نه از طریق دسترسی مستقیم به وضعیت داخلی انجام شود.

| جزء | جهت | قرارداد |
|---|---|---|
| Architecture Coordinator | هر دو | CoordinatorContract |
| Container | خروجی | EngineContract |
| Event Coordinator | خروجی | EventContract (در صورت رویداد) |
| Manifest Coordinator | ورودی/خروجی | ManifestContract |
| Runtime Coordinator | خروجی | RuntimeContract |

قاعدهٔ کلیدی: هیچ Coordinator نباید به وضعیت داخلی Coordinator دیگر دسترسی مستقیم داشته باشد؛ ارتباط فقط از طریق قرارداد و رویداد است. این اصل، جداسازی مسئولیت و قابلیت جایگزینی را تضمین می‌کند.

## سیاست جایگزینی
هماهنگ‌کنندهٔ Runtime در حالت پیش‌فرض `fixed` است و جایگزینی آن فقط با ADR رسمی مجاز است. در صورت نیاز به تعویض‌پذیری، باید حداقل دو پیاده‌سازی مستقل موجود و هر دو همان نسخهٔ قرارداد را ارضا کنند. تست سازگاری قرارداد (Contract Test) برای همهٔ پیاده‌سازی‌ها الزامی است.

## چک‌لیست پذیرش
- [ ] قرارداد هماهنگ‌کننده با امضای دقیق پیاده شده.
- [ ] ترتیب فراخوانی مستند و رعایت شده.
- [ ] رفتار در خطا برای هر سناریو قطعی است.
- [ ] هیچ دسترسی مستقیم به وضعیت داخلی Coordinator دیگر وجود ندارد.
- [ ] تست رگرسیون برای بوت و shutdown سبز است.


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
