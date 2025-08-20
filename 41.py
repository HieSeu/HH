chuoi = input("Nhap chuoi: ")
tap = input("Nhap cac ky tu muon xoa: ")
print("Ket qua:", "".join(c for c in chuoi if c not in tap))