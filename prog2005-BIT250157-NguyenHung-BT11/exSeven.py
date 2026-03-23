def luuFile():
    file = open('DSnhanvien.txt', 'w', encoding='utf-8')
    file.writelines("nv01;Tuấn;18\n")
    file.writelines("nv02;Hồng;45\n")
    file.writelines("nv03;An;22\n")
    file.writelines("nv04;Mai;23\n")
    file.close()

luuFile()


def luuFile():
    file = open('DSnhanvien.csv', 'w', encoding='utf-8')
    file.writelines("nv01;Tuấn;18\n")
    file.writelines("nv02;Hồng;45\n")
    file.writelines("nv03;An;22\n")
    file.writelines("nv04;Mai;23\n")
    file.close()

luuFile()