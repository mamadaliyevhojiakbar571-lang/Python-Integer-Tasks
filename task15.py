n = int(input("Uch xonali son: "))
yuzlar = n // 100
onlar = (n // 10) % 10
birlar = n % 10
teskari = onlar * 100 + yuzlar * 10 + birlar
print(f"Natija: {teskari}")