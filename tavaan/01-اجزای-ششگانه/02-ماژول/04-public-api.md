# 4. API عمومی — ماژول

> **شناسه:** DOC-MOD-04 · **جزء:** ماژول (Module) · **جنبه:** API عمومی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، سطح API عمومی جزء را مشخص می‌کند: قراردادها، متدها و امضاهایی که دیگر اجزا مجاز به فراخوانی‌شان هستند. ممیزی API تضمین می‌کند که فقط سطح عمومی پایدار و مستند است و جزئیات درونی پنهان می‌مانند.

## در مورد ماژول

ModuleContract با متدهای install/enable/disable/uninstall/migrate/rollback/routes/services/events/permissions. رویدادهای دامنه روی Event Bus انتشار می‌یابند تا ماژول‌های دیگر واکنش نشان دهند.
