# 4. API عمومی — اتوبوس رویداد

> **شناسه:** DOC-ENG-EVENT-BUS-04 · **جزء:** اتوبوس رویداد (Event Bus) · **جنبه:** API عمومی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، سطح API عمومی جزء را مشخص می‌کند: قراردادها، متدها و امضاهایی که دیگر اجزا مجاز به فراخوانی‌شان هستند. ممیزی API تضمین می‌کند که فقط سطح عمومی پایدار و مستند است و جزئیات درونی پنهان می‌مانند.

## در مورد اتوبوس رویداد

API عمومی این موتور قرارداد EngineContract است. پیاده‌سازی `EngineContract` با چرخهٔ `register` / `boot` / `shutdown`. قرارداد اختصاصی این موتور `Engine\\EventBusContract` نام دارد و در `Contracts/` هر بسته ق…
