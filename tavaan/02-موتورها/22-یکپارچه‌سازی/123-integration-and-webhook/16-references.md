# 16. منابع و پیوندها — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-16 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** منابع و پیوندها
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

وابستگی‌ها، ADRهای مربوط، اجزای مرتبط و منابع خارجی این موتور را فهرست می‌کند.

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)، موتور 29 — Secret (اسرار)، موتور 67 — Queue (صف)، موتور 70 — Outbox (صندوق خروجی)

## ADRهای مربوط

- ADR-001: کتابخانهٔ رسانه به‌عنوان سرویس ترکیب‌کنندهٔ موتورهای موجود.
- ADR-002: لایه‌بندی و وابستگی.
- ADR-003: تعریف سرویس و swappable.
- ADR-014: رفتار در حالت بقا و پرداخت (در صورت مربوط بودن).

## اجزای مرتبط

- گروه `integration`: سایر اجزای هم‌گروه (فهرست کاتالوگ ۰۲-موتورها یا ۰۳-سرویس‌ها).
- قرارداد پایه: `EngineContract`.

## منابع خارجی

- PSR-4 (در صورت مربوط بودن به بارگذاری).
- PHP 8.4 RFCs (قابلیت‌های زبان).
- مدل تهدید STRIDE (جنبهٔ ۰۹).

## نگاشت جنبه‌ها

| جنبه | فایل |
|---|---|
| هدف و دامنه | 01-goal-scope.md |
| قراردادها | 07-contracts.md |
| رفتار | 05-behavior.md |
| خوانای ماشین | 17-machine-readable.md |

## چک‌لیست پذیرش

- [ ] وابستگی‌ها فهرست شده.
- [ ] ADRهای مربوط ارجاع داده شده.
- [ ] اجزای مرتبط معرفی شده.


---


<!-- A5-DEEPEN -->

---
## وابستگی‌ها با جهت

این جزء وابستگی مستقیم به اجزای زیر دارد؛ همه از طریق قرارداد حل می‌شوند و هیچ وابستگی پنهانی به پیاده‌سازی مجاز نیست.

| جزء | جهت | نحوهٔ حل |
|---|---|---|
| `engine.http-client` | مصرف‌کننده (consumes) | قرارداد `engine.http-client` از طریق کانتینر |
| `engine.secret` | مصرف‌کننده (consumes) | قرارداد `engine.secret` از طریق کانتینر |
| `engine.queue` | مصرف‌کننده (consumes) | قرارداد `engine.queue` از طریق کانتینر |
| `engine.outbox` | مصرف‌کننده (consumes) | قرارداد `engine.outbox` از طریق کانتینر |
## جدول کامل ADRهای مربوط

هر ADR رفتار قطعی برای این جزء تعریف می‌کند؛ ارجاع به متن ADR در مخزن رسمی الزامی است.

| ADR | عنوان | ارتباط با این جزء |
|---|---|---|
| ADR-001 | کتابخانهٔ رسانه به‌عنوان سرویس | این جزء مستقل است و فقط از طریق قرارداد با دیگر اجزا گفت‌وگو می‌کند. |
| ADR-002 | لایه‌بندی و وابستگی | لایهٔ `2` و جهت وابستگی فقط به‌سمت پایین قطعی شده. |
| ADR-003 | تعریف سرویس و swappable | در صورت `swappable=true`، قرارداد `EngineContract` نقطهٔ واحد جابجایی است. |
| ADR-014 | رفتار در حالت بقا و پرداخت | بقای `non-vital` (`غیرحیاتی`) رفتار خرابی را قطعی می‌کند. |
## اجزای مرتبط (گروه `integration`)

۱. سایر اجزای هم‌گروه `integration` در کاتالوگ `02-موتورها` یا `03-سرویس‌ها`.
۲. هماهنگی درون‌گروهی از طریق رویداد و Coordinator گروه `integration`.
۳. هیچ فراخوانی مستقیم به جزء هم‌گروه مجاز نیست؛ فقط قرارداد یا رویداد.
## منابع خارجی گسترده

این منابع استاندارد و RFC‌هایی‌اند که پیاده‌سازی باید با آن‌ها سازگار باشد.

۱. **PSR-4**: استاندارد بارگذاری خودکار کلاس؛ در صورت مشاروع بودن به Autoloader و قرارداد بارگذاری.
۲. **PSR-11**: `ContainerInterface`؛ کانتینر Tavaan با این قرارداد سازگار است.
۳. **PSR-12**: استاندارد قالب‌بندی کد؛ همهٔ کد PHP با این استاندارد بازبینی شود.
۴. **PSR-16**: `CacheInterface`؛ در صورت مشاروع بودن به اجزای گروه `cache`.
۵. **PHP 8.4 RFC: Property Hooks**: برای property محاسبه‌شده در value-object.
۶. **PHP 8.4 RFC: `readonly`**: برای immutable در domain و value-object.
۷. **PHP 8.4 RFC: Enums**: برای status و type پایدار.
۸. **PHP RFC: `sodium_memzero`**: برای پاک‌سازی کلید در گروه `security`.
۹. **STRIDE (مدل تهدید مایکروسافت)**: شش ردهٔ تهدید Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege؛ نگاشت هر تهدید به جنبهٔ ۰۹ امنیت این جزء الزامی است.
۱۰. **OWASP Top 10**: ریسک‌های وب؛ برای اجزای گروه `presentation` و `server`.
۱۱. **RFC 7231 (HTTP semantics)**: برای status code و method در گروه `server` و `presentation`.
۱۲. **ICU + CLDR**: برای بومی‌سازی و تقویم فارسی در گروه `localization` و `persian-first`.
## نگاشت کامل جنبه‌ها

نگاشت کامل ۱۷ جنبه + مکمل ایجنت با شناسهٔ DOC هر فایل.

| جنبه | فایل | شناسهٔ DOC |
|---|---|---|
| ۱. هدف و دامنه | 01-goal-scope.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-01 |
| ۲. مفاهیم کلیدی | 02-concepts.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-02 |
| ۳. معماری و ساختار | 03-architecture.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-03 |
| ۴. API عمومی | 04-public-api.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-04 |
| ۵. رفتار و منطق | 05-behavior.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-05 |
| ۶. پیکربندی | 06-config.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-06 |
| ۷. قراردادها | 07-contracts.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-07 |
| ۸. توسعه‌پذیری | 08-extensibility.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-08 |
| ۹. امنیت | 09-security.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-09 |
| ۱۰. عملکرد | 10-performance.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-10 |
| ۱۱. مدیریت خطا | 11-error-handling.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-11 |
| ۱۲. تست و اعتبارسنجی | 12-testing.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-12 |
| ۱۳. نمونهٔ عملی | 13-example.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-13 |
| ۱۴. معیار پذیرش | 14-acceptance.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-14 |
| ۱۵. محدودیت‌ها | 15-limitations.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-15 |
| ۱۶. منابع و پیوندها | 16-references.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-16 |
| ۱۷. خوانای ماشین | 17-machine-readable.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-17 |
| مکمل ایجنت | Agent.md | DOC-ENG-INTEGRATION-AND-WEBHOOK-AGENT |
## ترتیب مطالعهٔ پیشنهادی

برای فهم صحیح، فایل‌ها به این ترتیب خوانده شوند.

۱. ابتدا README برای نمای کلی و مانیفست.
۲. سپس 01-goal-scope و 02-concepts برای درک هدف.
۳. سپس 07-contracts و 04-public-api برای امضای رسمی.
۴. سپس 05-behavior برای منطق دقیق.
۵. سپس 09-security و 11-error-handling برای مرز ایمنی.
۶. سپس 12-testing و 14-acceptance برای معیار پذیرش.
۷. در پایان 15-limitations (همین فایل) و 16-references (همین فایل) برای مرزها و وابستگی‌ها.
۸. Agent.md برای خلاصهٔ ایجنت‌محور.
## واژگان‌نامهٔ پروژه

این واژگان برای همخوانی اصطلاحات در مستندسازی و کد است.

| واژه | تعریف |
|---|---|
| قرارداد (Contract) | رابط رسمی PHP که رفتار جزء را تعریف می‌کند و نقطهٔ واحد وابستگی است. |
| مانیفست (Manifest) | بلوک JSON در README با شناسه، گروه، لایه، پروفایل و بقا. |
| جنبه (Aspect) | یکی از ۱۷ پروندهٔ موضوعی در هر پوشهٔ ممیزی (هدف، رفتار، امنیت و ...). |
| پروفایل (Profile) | حالت پیکربندی اجرا: `shared`، `full` یا `dev`. |
| بقا (Survival) | رفتار خرابی: `vital` (لغو بوت) یا `non-vital` (غیرفعال‌شدن محلی). |
| لایه (Layer) | سطح وابستگی از ۰ (هسته) تا ۳ (کاربرد). |
| فاز (Phase) | ترتیب بوت عددی در مانیفست؛ کوچک‌تر = زودتر. |
| swappable | قابلیت جابجایی پیاده‌سازی در زمان اجرا از طریق قرارداد. |
| DOC ID | شناسهٔ پایدار سند به‌فرم `DOC-<پیشوند>-<شماره جنبه>`. |
| STRIDE | مدل تهدید شش‌گانه برای تحلیل امنیت در جنبهٔ ۰۹. |
## فرادادهٔ نسخه‌گذاری

این فراداده برای ابزار انتشار و migration خودکار معیار است.

| ویژگی | مقدار |
|---|---|
| شناسهٔ مانیفست | `engine.integration-and-webhook` |
| پیشوند DOC | `DOC-ENG-INTEGRATION-AND-WEBHOOK-` |
| گروه | `integration` |
| لایه | `2` |
| فاز بوت | `690` |
| پروفایل | `shared، full` |
| بقا | `non-vital` (`غیرحیاتی`) |
| نسخهٔ قرارداد | قفل پس از انتشار؛ تغییر نیازمند ADR |
## نقشهٔ وابستگی معکوس

این بخش برای تحلیل تأثیر تغییرات قرارداد ضروری است.

۱. هر جزء که در `depends_on` خود به `engine.integration-and-webhook` ارجاع دهد، مصرف‌کنندهٔ این جزء است.
۲. نقشهٔ وابستگی معکوس باید در زمان تغییر قرارداد بازبینی شود تا خرابی مصرف‌کننده‌ها شناسایی شود.
۳. هیچ تغییر breaking در قرارداد بدون اعلام migration و پنجرهٔ deprecation مجاز نیست.
۴. ابزار خودکارسازی باید هم `depends_on` مستقیم و هم معکوس آن را برای تأثیرسنجی بررسی کند.
## همخوانی با اصول Tavaan

این جزء باید با اصول زیر سازگار بماند؛ هر نقض باید در ADR مستند شود.

۱. فارسی‌محور بودن: پیام‌ها و خروجی پیش‌فرض فارسی با کلید پایدار.
۲. بدون وابستگی خارجی: هیچ بستهٔ Composer خارجی.
۳. موتورمحور: تعامل فقط از طریق قرارداد.
۴. ممیزی کامل: همهٔ ۱۷ جنبه + Agent در پوشه موجود است.
۵. قابل استخراج: پوشه مستقل و قابل انتقال به مخزن جدا.
## چک‌لیست پذیرش (افزوده)

- [ ] جهت وابستگی‌ها مستند شده.
- [ ] هر ADR مربوط ارجاع و تأیید شده.
- [ ] اجزای هم‌گروه معرفی شده.
- [ ] منابع خارجی با نسخهٔ پایدار ارجاع شده.
- [ ] نگاشت کامل جنبه‌ها با DOC ID موجود است.
- [ ] ترتیب مطالعه قطعی شده.
- [ ] هیچ وابستگی پنهانی به پیاده‌سازی خارجی نیست.
