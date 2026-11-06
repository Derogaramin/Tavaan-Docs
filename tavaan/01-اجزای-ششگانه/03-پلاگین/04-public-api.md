# 4. API عمومی — پلاگین

> **شناسه:** DOC-PLG-04 · **جزء:** پلاگین (Plugin) · **جنبه:** API عمومی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، سطح API عمومی جزء را مشخص می‌کند: قراردادها، متدها و امضاهایی که دیگر اجزا مجاز به فراخوانی‌شان هستند. ممیزی API تضمین می‌کند که فقط سطح عمومی پایدار و مستند است و جزئیات درونی پنهان می‌مانند.

## در مورد پلاگین

PluginContract با متدهای install/enable/disable/uninstall/hooks/events/settings/permissions. قلاب‌ها با اولویت اجرا می‌شوند تا چند پلاگین به ترتیب مشخص واکنش نشان دهند.
