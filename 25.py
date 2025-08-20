chuoi = input("Nhap chuoi: ")
ky_tu = input("Nhap ky tu: ")
dem = 0
for c in chuoi:
    if c == ky_tu:
        dem += 1
print("So lan xuat hien:", dem)