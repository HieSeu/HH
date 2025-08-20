chuoi = input("Nhap chuoi: ").lower()
alphabet = "abcdefghijklmnopqrstuvwxyz"
du = True
for c in alphabet:
    if c not in chuoi:
        du = False
        break
print("Ket qua:", du)