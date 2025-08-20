chuoi = input("Nhap chuoi: ")
print("Ket qua:", chuoi[::-1] if len(chuoi) % 4 == 0 else chuoi)