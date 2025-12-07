from teema5_Module import*

# #1
# a=5
# b=int_kontroll(input("Sisesta teine arv: "))
# c=summa(a,b)
# print(f"Arvude {a} ja {b} summa on {c}.")

# #2
# print("Funktsiooni arithmetic() kasutamine: ")
# for i in range(5):
#     x=float_kontroll(input("Sisesta esimene arv: "))
#     y=float_kontroll(input("Sisesta teine arv: "))
#     op=input("Sisesta tehe (+, -, *, /, **): ")
#     print(f"{x}{op}{y}={arithmetic(x,y,op)}")

# #3
# while True:
#     try:
#         aasta=int(input("Sisesta aasta: "))
#     except ValueError:
#         print("Invalid int")
#     if is_year_leap(aasta):
#         print(f"{aasta} on liigaasta")
#     else:
#         print(f"{aasta} on tavaline aasta")

# #4
# while True:
#     try:
#         num=float_kontroll(input("Sisesta küljepikkus: "))
#     except ValueError:
#         print("Invalid int")
#     S, P, d=square(num)
#     print(f"Pindala on {S}, ümbermõõt on {P}, diagonaal on {d}")

# #5
# for i in range(5):
#     try:
#         kuud = int(input("Sisesta kuu arv: "))
#     except ValueError:
#         print("Viga! Invalid kuu arv")
#     print(f"Sa sisestad kuu: {season(kuud)}")

# #6 Test
# for num in [2, 4, 7, 9, 13, 15]:
#     if is_prime(num):
#         print(f"{num} on algarv")
#     else:
#         print(f"{num} on kordarv")

# #7 Test
# test_dates = [(28, 2, 2023), (29, 2, 2024), (31, 4, 2023), (32, 1, 2023)]
# for p, k, a in test_dates:
#     if date(p, k, a):
#         print(f"{p}.{k}.{a} on õige kuupäev")
#     else:
#         print(f"{p}.{k}.{a} on vale kuupäev")

# #8 Test
# tekst = "Tere maailm"
# võti = "salakiri"
# krüptitud = XOR_cipher(tekst, võti)
# print(f"Krüpteeritud: {krüptitud}")
# dekrüptitud = XOR_uncipher(krüptitud, võti)
# print(f"Dekrüpteeritud: {dekrüptitud}")

# #9 Test
# numbrid = [1, 2, 3, 4, 5]
# print(f"Keskmine: {average(numbrid)}")
# print(f"Keskmine tühja järjendi puhul: {average([])}")

# #10 Test
# print(f"Väikseim ja suurim: {min_max(numbrid)}")

# #11 Test
# järjend = [1, 2, 2, 3, 4, 4, 5]
# print(f"Ainulaadsed: {unique_elements(järjend)}")

# Test Pangahoius #5
print("Test Pangahoius:")
summa = 1000
aastad = 5
lõppsumma = bank(summa, aastad)
print(f"Algsumma: {summa}€, {aastad} aasta pärast: {lõppsumma}€")