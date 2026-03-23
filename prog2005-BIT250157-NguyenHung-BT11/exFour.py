arr = [ 3, 8, 9, 2, 5, 10, 8]

arr.append(6)
print(arr)

k = int(input("Nhập số cần xem tần xuất xuất hiện: "))
b = arr.count(k)
print(f"Số lần xuất hiện của số {k} là: {b}" )

tong = 0
for i in arr:
    tong = tong + int(i)

print(f"Tổng các số trong danh sách là: {tong}")

print("Danh sách sau khi sắp xếp là:")
arr.sort()
print(arr)
print()

print("Danh sách sau xóa")
arr.clear()
print(arr)