n = input("Nhập chỗi số nguyên dương để thực hiện:   ")
o =0 
p = 1
for i in n:

    if int(i)  % 2 == 0:
        print(f"Đã tìm thấy số nguyên dương thứ {p}: {i}")
        o = o + int(i)
        p = p +1
        
    else:
        pass
print(f"Tổng các số chẵn là: {o}")

