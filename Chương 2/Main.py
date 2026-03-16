from numpy.ma.core import mean

from MyLiB import TonTai, DemSoLuong
import sys
# Hoặc sử dụng from MyLib import *
lstA = [5, 7, 8, 9, 10, 20, 15, 8, 7, 4, 3, 8, 10, 15, 17, 19]
lstB = []
lstC = []
# Với mỗi phần tử trong danh sách ban đầu lstA
for x in lstA:
    # Nếu phần tử x đó chưa có trong danh sách kết quả lstB
    # Gọi hàm
    if TonTai(x, lstB) == False:
        # Đưa phần tử x vào lstB
        lstB.append(x)
        # Đếm số lần x trong lstA vào biến đếm
        # Gọi hàm
        soluong = DemSoLuong(x, lstA)

        # Đưa kết quả biến đếm vào lstC
        lstC.append(soluong)
# Duyệt qua lstB và lstC rồi in ra
for i in range(len(lstB)):
    print(lstB[i], ":", lstC[i])

