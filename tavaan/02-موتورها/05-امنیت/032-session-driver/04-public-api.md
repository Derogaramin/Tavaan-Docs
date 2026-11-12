# 4. API عمومی — درایور نشست

> **شناسه:** DOC-ENG-SESSION-DRIVER-04 · **جزء:** درایور نشست (Session Driver) · **جنبه:** API عمومی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، سطح API عمومی جزء را مشخص می‌کند: قراردادها، متدها و امضاهایی که دیگر اجزا مجاز به فراخوانی‌شان هستند. ممیزی API تضمین می‌کند که فقط سطح عمومی پایدار و مستند است و جزئیات درونی پنهان می‌مانند.

## در مورد درایور نشست

API عمومی این موتور قرارداد EngineContract است. پیاده‌سازی `EngineContract` با چرخهٔ `register` / `boot` / `shutdown`. قرارداد اختصاصی این موتور `Engine\\SessionDriverContract` نام دارد و در `Contracts/` هر ب…
