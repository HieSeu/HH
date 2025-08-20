chuoi = input("Nhap chuoi: ")
tong = 0
for c in chuoi:
    if c.isdigit():
        tong += int(c)
print("Ket qua:", tong)