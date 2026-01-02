n = int(input("Uch xonali son: "))
teskari = (n % 10) * 100 + (n // 10 % 10) * 10 + (n // 100)
print(f"Teskari son: {teskari}")