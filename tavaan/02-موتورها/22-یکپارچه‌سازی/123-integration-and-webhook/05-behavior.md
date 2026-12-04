# 5. رفتار و منطق — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-05 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** رفتار و منطق
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

رفتار، چرخهٔ عمر، الگوریتم و حالت‌های مرزی این موتور را قطعی می‌کند تا هیچ رفتار تعریف‌نشده‌ای باقی نماند.

## ماشین حالت

```
        register()           boot()
[Unregistered] ──────▶ [Registered] ──────▶ [Booted]
                                              │
                                              │ shutdown()
                                              ▼
                                         [Shutdown]
```

قواعد:
۱. انتقال خارج از مسیر بالا باید استثنا دهد.
۲. پس از Shutdown، تنها `register()` مجاز است (چرخهٔ جدید).
۳. هر متد قرارداد فقط در حالت Booted کار می‌کند (مگر `register`/`shutdown`).

## الگوریتم اصلی (شبه‌کد)

```
FUNCTION boot():
    load config (aspect 06)
    resolve dependencies via their contracts
    initialize internal state
    state := Booted
    IF survival == 'vital' AND not ready:
        RAISE EngineStateException

FUNCTION main_operation():
    PRE: state == Booted
    validate input
    perform responsibility
    ON ERROR: raise typed exception (aspect 11)
    return result

FUNCTION shutdown():
    release resources
    state := Shutdown
```

## حالت‌های مرزی

| حالت | رفتار مورد انتظار |
|---|---|
| ورودی نامعتبر | استثنای اعتبارسنجی (جنبهٔ ۱۱) |
| وابستگی در دسترس نیست | استثنای وابستگی + (در صورت غیرحیاتی) ادامه |
| منابع تمام | رد درخواست با استثنا |
| shutdown دوبار | Idempotent؛ بار دوم no-op |

## رفتار هم‌زمانی

۱. این موتور باید thread-safe در معنای PHP (per-request) باشد.
۲. حالت مشترک باید محافظت‌شده باشد.
۳. در Profile Worker، باید reentrant باشد.

## رفتار در حالت بقا

در حالت بقا غیرفعال یا به حالت حداقلی کاهش می‌یابد. عملکردی که به این موتور وابسته است، در صف قرار می‌گیرد یا با fallback اجرا می‌شود.



<!-- A6-DEEPEN-START -->


## ماشین حالت کامل (گسترش‌یافته)

ماشین حالت این یکپارچه‌سازی و Webhook با پنج حالت پایه و دو حالت خطا قطعی می‌شود. هر انتقال حالت تنها از یک منبع مجاز آغاز می‌شود و هر انتقال غیرمجاز باید با استثنای نوع‌دار `EngineStateException` (جنبهٔ ۱۱) پاسخ داده شود.

```
                register()                boot()
  [Unregistered] ─────────▶ [Registered] ─────────▶ [Booting]
       ▲                          │                       │
       │                          │ unregister()          │ on ready
       │                          ▼                       ▼
       │                     [Unregistered]           [Booted]
       │                                                 │
       │ shutdown()                                       │ error()
       │   (چرخهٔ جدید)                                    ▼
       └─────────────────────────────────────────── [Failed] ──▶ (تنها register)
                                                         ▲
                                                         │ degrade()
                                                         │
                                                      [Degraded]
                                                         │
                                                         │ shutdown()
                                                         ▼
                                                    [Shutdown]
                                                         │
                                                         │ register()
                                                         ▼
                                                   [Registered]
```

توضیح حالت‌ها:

| حالت | معنا | ورودی مجاز | خروجی مجاز |
|---|---|---|---|
| Unregistered | شیء ساخته شده ولی هنوز ثبت‌نشده | `register()` | هیچ متد قرارداد |
| Registered | ثبت‌شده ولی هنوز بوت‌نشده | `boot()`، `unregister()` | هیچ متد قرارداد |
| Booting | در حال راه‌اندازی (کوتاه‌مدت) | هیچ (منتظر کامل‌شدن boot) | هیچ |
| Booted | آمادهٔ خدمت | تمام متدهای قرارداد | نتیجهٔ قرارداد |
| Degraded | خدمت با ظرفیت کاهش‌یافته (فقط non-vital) | متدهای readonly | نتیجهٔ محدود |
| Failed | شکست غیرقابل‌بازیابی | `register()` (چرخهٔ جدید) | استثنا |
| Shutdown | منابع آزاد شده | `register()` (چرخهٔ جدید) | هیچ |

قواعد انتقال (این قواعد در کد به‌صورت assertions پیاده می‌شوند):

۱. تنها انتقال‌های نشان‌داده‌شده در نمودار بالا مجازند؛ هر انتقال دیگر `EngineStateException` می‌اندازد.
۲. `boot()` تنها از `Registered` مجاز است؛ از `Booted` یا `Shutdown` مجاز نیست.
۳. `shutdown()` idempotent است: فراخوانی دوم روی `Shutdown` یک no-op است و استثنا نمی‌اندازد.
۴. `degrade()` تنها برای جزء non-vital مجاز است؛ فراخوانی آن روی جزء vital باید `Failed` تولید کند.
۵. از `Failed` تنها `register()` باز می‌گردد و یک نمونهٔ تازه می‌سازد (چرخهٔ جدید).
۶. هر متد قرارداد خارج از `Booted` (یا `Degraded` برای readonly) باید استثنا دهد.

## الگوریتم‌های اصلی (شبه‌کد گسترش‌یافته)

```text
FUNCTION register(registry: ContractRegistry): void
    PRE: state == Unregistered
    assert dependencies resolvable via registry (deps: engine.http-client, engine.secret, engine.queue, engine.outbox)
    store registry reference
    state := Registered
    POST: state == Registered

FUNCTION boot(config: ConfigBag): void
    PRE: state == Registered
    state := Booting
    TRY
        load aspect-06 config (schema-validated)
        resolve each dependency via its contract
        initialize internal state (maps, pools, handlers)
        IF survival == 'vital' AND NOT ready():
            state := Failed
            RAISE EngineStateException('vital boot failed')
        state := Booted
    CATCH BootException AS e
        state := (survival == 'vital') ? Failed : Degraded
        RAISE typed exception (aspect 11) WITH e
    FINALLY
        IF state == Booting: state := Failed   // guard against partial boot

FUNCTION main_operation(input: Input): Result
    PRE: state IN (Booted, Degraded) AND (state != Degraded OR is_readonly(input))
    validate input (aspect 09 + 11)
    IF invalid: RAISE ValidationException (aspect 11)
    perform responsibility (group: integration)
    ON ResourceExhausted: RAISE ResourceException; do NOT corrupt state
    ON DependencyUnavailable:
        IF survival == 'vital': state := Failed; RAISE
        ELSE: state := Degraded; RAISE DegradedException (caller may retry)
    return strongly-typed Result
    POST: state unchanged (operation is state-preserving)

FUNCTION shutdown(): void
    PRE: state IN (Booted, Degraded, Failed)
    IF state == Shutdown: RETURN (idempotent)
    state := Shutdown  // mark first so concurrent callers exit fast
    release resources (close handles, flush buffers, detach listeners)
    POST: state == Shutdown
```

## حالت‌های مرزی (گسترش‌یافته)

این جدول حداقل هشت حالت مرزی را پوشش می‌دهد. هر ردیف باید در آزمون واحد (جنبهٔ ۱۲) بازتولید شود.

| # | حالت مرزی | محرک | رفتار مورد انتظار | استثنا/کد |
|---|---|---|---|---|
| ۱ | ورودی نامعتبر (نوع/محدوده) | کاربر یا فراخوانندهٔ بالادست | رد فوری، عدم تغییر حالت | `ValidationException` |
| ۲ | وابستگی در دسترس نیست | `boot()` | vital→Failed؛ non-vital→Degraded | `DependencyException` |
| ۳ | منابع تمام (حافظه/اتصال) | `main_operation()` | رد درخواست، عدم خرابی حالت | `ResourceException` |
| ۴ | `shutdown()` دوبار | فراخواننده | idempotent، no-op | هیچ |
| ۵ | `boot()` دوبار روی Booted | فراخواننده | رد، حفظ حالت Booted | `EngineStateException` |
| ۶ | فراخوانی متد قرارداد روی Shutdown | فراخواننده | رد با پیام روشن | `EngineStateException` |
| ۷ | قطع منبع بیرونی میان عملیات | I/O | rollback جزئی، گذار به Degraded (non-vital) یا Failed (vital) | `ResourceException` |
| ۸ | timeout در عملیات اصلی | watcher | قطع، آزادسازی منبع، رد درخواست | `TimeoutException` |
| ۹ | ورودی با اندازهٔ بزرگ | کاربر | اعتبارسنجی حد ابعاد پیش از پردازش | `ValidationException` |
| ۱۰ | ترتیب boot نادرست (وابستگی هنوز آماده نیست) | هماهنگ‌کننده | رد، ارائهٔ فهرست وابستگی‌های ناآماده | `DependencyException` |

## قواعد هم‌زمانی

این جزء در زنجیرهٔ راه‌اندازی فریمورک قرار دارد و رفتار آن باید قطعی و قابل‌آزمون باشد.

۱. **مدل هم‌زمانی PHP**: این یکپارچه‌سازی و Webhook در مدل per-request اجرا می‌شود؛ thread ایمنی به‌معنای امنیت میان workerهای مستقل و reentrancy در Profile Worker است.
۲. **حالت مشترک**: هر حالت مشترک باید محافظت‌شده باشد؛ پیشنهاد الگو read-copy-update یا قفل صریح روی ناحیهٔ بحرانی.
۳. **Reentrancy در Worker**: در Profile Worker، تابع `main_operation()` باید reentrant باشد؛ یعنی فراخوانی تودرتو در یک worker نباید حالت مشترک را خراب کند.
۴. **عدم قفل سراسری**: هیچ قفل سراسری‌ای نباید کل عملیات را serialize کند؛ قفل فقط روی ناحیهٔ بحرانی.
۵. **ترتیب مشاهده**: نوشته‌های انجام‌شده پیش از گذار به `Booted` باید برای همهٔ خوانندگان بعدی مرئی باشد (memory barrier از طریق `state := Booted` در انتها).
۶. **Shutdown هم‌زمان**: هنگام shutdown، فراخوانی‌های در حال اجرا باید یا تکمیل شوند (graceful) یا با timeout قطع شوند؛ هرگز state نیمه‌آماده برجای نماند.

## رفتار در حالت بقا (Survival)

چون بقا = non-vital است، خرابی این جزء نباید کل سیستم را متوقف کند؛ رفتار در حالت بقا به‌صورت degraded (non-breaking) طبق ADR-014 تعیین می‌شود.

جدول رفتار بقا:

| سناریو | بقا vital | بقا non-vital |
|---|---|---|
| شکست در `boot()` | گذار به `Failed`، توقف بوت کل سیستم | گذار به `Degraded`، ادامه با ظرفیت محدود |
| شکست در `main_operation()` | گذار به `Failed`، رد درخواست | رد این درخواست، حفظ حالت `Booted`/`Degraded` |
| قطع وابستگی در زمان اجرا | `Failed`، نیاز به چرخهٔ جدید | `Degraded`، تلاش مجدد ممکن |
| منابع تمام | رد درخواست، حفظ حالت | رد درخواست، گذار به `Degraded` در صورت تکرار |

رفتار در حالت بقا طبق **ADR-014** تعیین می‌شود و این جدول تنها آن را برای `یکپارچه‌سازی و Webhook` (`engine.integration-and-webhook`) عینی می‌کند.

## نشت حالت و یکنواختی

۱. هر فراخوانی `main_operation()` باید به‌جز کش صریح، نتیجهٔ یکسانی برای ورودی یکسان بدهد.
۲. هیچ حالتی نباید میان درخواست‌ها (در مدل per-request) نشت کند؛ هر کارگر نمونهٔ تازه می‌گیرد یا حالت را reset می‌کند.
۳. کش فقط زمانی مجاز است که کلید آن از پیکربندی (جنبهٔ ۰۶) قابل‌کنترل باشد و انقضا داشته باشد.

<!-- A6-DEEPEN-END -->
## چک‌لیست پذیرش

- [ ] ماشین حالت رسم‌بندی شده.
- [ ] الگوریتم اصلی شبه‌کد دارد.
- [ ] حالت‌های مرزی پوشش داده شده.
- [ ] رفتار هم‌زمانی و بقا قطعی است.
