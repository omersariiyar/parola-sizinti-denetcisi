# Parola sızıntı denetçisi

Bir parolanın bilinen veri sızıntılarında geçip geçmediğini [Have I Been Pwned](https://haveibeenpwned.com/Passwords) üzerinden kontrol eden komut satırı aracı. Dış bağımlılığı yok.

Parolanın kendisi bilgisayarından çıkmaz. Araç parolanın SHA-1 özetini hesaplar ve yalnızca ilk 5 karakterini sunucuya yollar. Sunucu o 5 karakterle başlayan yüzlerce özeti döndürür, eşleşmeyi senin bilgisayarında arar. Böylece sunucu hangi parolayı sorduğunu bilemez, güvenliğini korursun.

## Kurulum ve çalıştırma

Python 3.12 ya da daha yeni bir sürüm gerekiyor.

```bash
git clone https://github.com/omersariiyar/parola-sizinti-denetcisi.git
cd parola-sizinti-denetcisi
pip install -e .
parola-kontrol
```

```text
Parola: password123
Sunucuya yalnızca SHA-1 özetinin ilk 5 karakteri (CBFDA) gönderildi.
Bu parola 2.266.677 sızıntıda geçiyor. Kullanma.
```

## English

Checks whether a password appears in known data breaches using the Have I Been Pwned range API. Only the first 5 characters of its SHA-1 hash are sent, so the server never learns which password you checked. Install with `pip install -e .` and run `parola-kontrol`.

## Lisans

MIT
