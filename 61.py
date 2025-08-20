chuoi = input("Nhap chuoi: ")
ket_qua = ""
for c in chuoi:
    if c not in ket_qua:
        ket_qua += c
print("Ket qua:", ket_qua)