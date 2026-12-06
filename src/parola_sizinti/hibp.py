import hashlib
import urllib.request

API_URL = "https://api.pwnedpasswords.com/range/"


def sha1(password: str) -> str:
    return hashlib.sha1(password.encode("utf-8")).hexdigest().upper()


def fetch_range(prefix: str) -> str:
    request = urllib.request.Request(
        API_URL + prefix,
        headers={"User-Agent": "parola-sizinti-denetcisi/0.1", "Add-Padding": "true"},
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        return response.read().decode("utf-8")


def leak_count(password: str) -> int:
    digest = sha1(password)
    prefix, suffix = digest[:5], digest[5:]
    for line in fetch_range(prefix).splitlines():
        found, _, count = line.partition(":")
        if found == suffix:
            return int(count)
    return 0
