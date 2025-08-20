chuoi = input("Nhap chuoi: ")
ky_tu = input("Nhap ky tu: ")
vi_tri = chuoi.find(ky_tu)
print("Ket qua:", chuoi[:vi_tri] if vi_tri != -1 else chuoi)