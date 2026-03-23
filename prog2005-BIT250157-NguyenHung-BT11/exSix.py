def baodanh(ten, tuoi):
    dic =  {ten: int(tuoi)}
    return dic

tong = 0
n = 0
for i in range(3):
    ten = input("Nhập tên: ")
    tuoi = input("Nhập tuổi: ")
    print(baodanh(ten,tuoi))
    n = n+1
    tong = tong + int(tuoi)

TB = tong / n
print(f"Độ tuổi Trung bình là : {TB}")



