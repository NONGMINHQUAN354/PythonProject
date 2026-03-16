#Dung function
from Demo02.MyLib import Kiemtratontai
#Hàm là 1 khối lệnh được thực thi khi gọi đến
#Hàm có thể trả lại dữ liệu tưd kết quả
#Hàm giúp tránh lặp lại mã
lstA = [0, 2, 3, 40, 27, 68, 98, 12, 3, 2, 40]
print(lstA)
a = int(input('Nhap a'))
tontai = Kiemtratontai(lstA,a)
if tontai == True:
    print(a, 'Co trong danh sach')
else:
    print(a, 'Khong co trong danh sach')