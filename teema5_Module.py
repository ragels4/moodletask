def summa(arv1: int, arv2: int) -> int:
    s = arv1 + arv2
    return s


def int_kontroll(sisend: str) -> int:
    while 1:
        try:
            arv = int(sisend)
            return arv
        except ValueError:
            sisend = input("Viga, proovi veel kord: ")


def summafloat(arv1: float, arv2: float) -> float:
    s = arv1 + arv2
    return s


def float_kontroll(sisend: str) -> float:
    while 1:
        try:
            arv = float(sisend)
            return arv
        except ValueError:
            sisend = input("Viga, proovi veel kord: ")


# 1
def arithmetic(a: float, b: float, tehe: str) -> any:
    if tehe in ["+", "-", "*", "/"]:
        if tehe == "/" and b == 0:
            vastus = "DIV/0"
        else:
            vastus = eval(f"{a}{tehe}{b}")
    else:
        vastus = "Tundmatu tehe"
    return vastus


# 2
def is_year_leap(aasta: int) -> bool:
    if aasta % 4 == 0:
        return True
    else:
        return False


# 3
def square(küljepikkus: float) -> any:
    pindala = küljepikkus ** 2
    ümbermoot = 4 * küljepikkus
    diagonaal = küljepikkus * 2 ** 0.5
    return pindala, ümbermoot, diagonaal


# 4
def season(kuu: int) -> str:
    if kuu == 12 or kuu == 1 or kuu == 2:
        vastuss = "Kuu: Talv"
    elif kuu == 3 or kuu == 4 or kuu == 5:
        vastuss = "Kuu: Kevad"
    elif kuu == 6 or kuu == 7 or kuu == 8:
        vastuss = "Kuu: Suvel"
    elif kuu == 9 or kuu == 10 or kuu == 11:
        vastuss = "Kuu: Sügis"
    else:
        vastuss = "Invalid kuu"
    return vastuss


# 5
def bank(a: float, years: int) -> float:
    for _ in range(years):
        a = a * 1.10
    return round(a, 2)


# 6
def is_prime(num: int):
    if num < 2:
        return False

    jagajad = []
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            jagajad.append(i)
            if i != num // i:
                jagajad.append(num // i)

    jagajad.sort()

    if jagajad:
        print(f"Arv {num} on kordarv. Jagajad: {jagajad}")
        return False
    else:
        return True


# 7
def date(päev: int, kuu: int, aasta: int) -> bool:
    if kuu < 1 or kuu > 12:
        return False

    if päev < 1:
        return False

    kuud_31 = [1, 3, 5, 7, 8, 10, 12]
    kuud_30 = [4, 6, 9, 11]

    if kuu in kuud_31 and päev > 31:
        return False
    elif kuu in kuud_30 and päev > 30:
        return False
    elif kuu == 2:
        if is_year_leap(aasta):
            if päev > 29:
                return False
        else:
            if päev > 28:
                return False

    return True


# 8
def XOR_cipher(sõne: str, võti: str) -> str:
    krüpteeritud = ""
    for i in range(len(sõne)):
        krüpteeritud += chr(ord(sõne[i]) ^ ord(võti[i % len(võti)]))
    return krüpteeritud


def XOR_uncipher(krüpteeritud: str, võti: str) -> str:
    dekodeeritud = ""
    for i in range(len(krüpteeritud)):
        dekodeeritud += chr(ord(krüpteeritud[i]) ^ ord(võti[i % len(võti)]))
    return dekodeeritud


# 9
def average(järjend: list) -> float:
    if not järjend:
        return None
    return sum(järjend) / len(järjend)


# 10
def min_max(järjend: list):
    if not järjend:
        return None
    väikseim = min(järjend)
    suurim = max(järjend)
    return väikseim, suurim


# 11
def unique_elements(järjend: list) -> list:
    ainulaadsed = []
    for element in järjend:
        if element not in ainulaadsed:
            ainulaadsed.append(element)
    return ainulaadsed