chuoi = input("Nhap chuoi: ")
dau4 = sum(1 for c in chuoi[:4] if c.isupper())
print("Ket qua:", chuoi.upper() if dau4 >= 2 else chuoi)
