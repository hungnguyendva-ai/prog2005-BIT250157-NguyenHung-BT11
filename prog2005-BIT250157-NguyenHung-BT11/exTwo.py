def insertion_sort(arr):
    o = 1
    for i in range(1, len(arr)):
        key = arr[i]       
        j = i - 1    
        print(f"Bước thứ {i}")    
        print(arr) 

        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
  


        arr[j + 1] = key
        o = o+1


    return arr


l1 = input("Nhập chuỗi thứ nhất: ")
l2 = input("Nhập chuỗi thứ hai: ")
l3 = input("Nhập chuỗi thứ ba: ")
l4 = input("Nhập chuỗi thứ tư: ")
l5 = input("Nhập chuỗi thứ năm: ")
arr3 = [int(len(l1)), int(len(l2)), int(len(l3)), int((len(l4))), int(len(l4)), int(len(l5))]
print(f"l1 = {int(len(l1))}, l2 = {int(len(l2))}, l2 = {int(len(l3))}, l4 = {int(len(l4))} l5 = {int(len(l5))}")

insertion_sort(arr3)
print(arr3)



def  binary_search(arr, target):
    left, right = 0, len(arr)-1
    while left <= right:
        mid = (left + right) //2
        if arr[mid] == target:
            return mid
        elif arr[mid]> target:
            left = mid + 1
        else:
            right = mid -1
    return "không tìm thấy kết quả cần tìm"

print()
print(f"l1 = {int(len(l1))}, l2 = {int(len(l2))}, l2 = {int(len(l3))}, l4 = {int(len(l4))} l5 = {int(len(l5))}")

h = int(input("Độ dài chuỗi cần tìm là: "))
tim = binary_search(arr3,h)
print(f"Thứ tự cần tìm nằm ở vị trí thứ {tim +1}")