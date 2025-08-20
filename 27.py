chuoi = input("Nhap chuoi: ")
ket_qua = ""
for i in range(len(chuoi)):
    if i % 2 != 0:   # giu ky tu o vi tri le
        ket_qua += chuoi[i]
print("Ket qua:", ket_qua)