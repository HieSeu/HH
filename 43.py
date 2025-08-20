import math
dai = float(input("Nhap chieu dai: "))
rong = float(input("Nhap chieu rong: "))
r = float(input("Nhap ban kinh: "))
h = float(input("Nhap chieu cao: "))
print("Dien tich hcn:", dai * rong, "cm2")
print("The tich tru:", round(math.pi * r * r * h, 3), "cm3")