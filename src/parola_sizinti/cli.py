import sys
import urllib.error

from parola_sizinti.hibp import leak_count, sha1


def main() -> int:
    password = input("Parola: ")
    if not password:
        print("Parola boş olamaz.", file=sys.stderr)
        return 2

    try:
        count = leak_count(password)
    except (urllib.error.URLError, TimeoutError):
        print("Have I Been Pwned'a bağlanılamadı. İnternet bağlantını kontrol et.", file=sys.stderr)
        return 2

    print(f"Sunucuya yalnızca SHA-1 özetinin ilk 5 karakteri ({sha1(password)[:5]}) gönderildi.")
    if count:
        formatted = f"{count:,}".replace(",", ".")
        print(f"Bu parola {formatted} sızıntıda geçiyor. Kullanma.")
        return 1

    print("Bu parola bilinen sızıntılarda bulunamadı.")
    return 0
