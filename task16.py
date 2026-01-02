n = int(input("Uch xonali son: "))
yuzlar = n // 100
onlar = (n // 10) % 10
birlar = n % 10
teskari = yuzlar * 100 + birlar * 10 + onlar
print(f"Natija: {teskari}")