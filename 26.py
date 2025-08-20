chuoi = input("Nhap chuoi: ")
vi_tri = int(input("Nhap vi tri can xoa (0-based): "))
if 0 <= vi_tri < len(chuoi):
    ket_qua = chuoi[:vi_tri] + chuoi[vi_tri+1:]
else:
    ket_qua = chuoi
print("Ket qua:", ket_qua)