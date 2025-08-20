chuoi = input("Nhap chuoi nhieu dong, dung \\n de xuong dong: ")
prefix = input("Nhap prefix: ")
dong = chuoi.split("\\n")
print("\n".join(prefix + d for d in dong))