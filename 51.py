chuoi = input("Nhap chuoi: ")
ket_qua = ""
for i in range(len(chuoi)):
    ket_qua += chuoi[i]
    if i < len(chuoi) - 1 and chuoi[i].isdigit() and chuoi[i+1].isdigit():
        ket_qua += "-"
print("Ket qua:", ket_qua)