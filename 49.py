chuoi = input("Nhap chuoi: ").lower()
nguyen_am = "aeiou"
dem = {c: chuoi.count(c) for c in nguyen_am if c in chuoi}
print("Ket qua:", dem)
