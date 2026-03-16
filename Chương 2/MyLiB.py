#Hàm kiểm tra tồn tại
def TonTai(x,lst):
    tontai = False
    for y in lst:
        if x==y:
            tontai = True
            break
    return tontai
#Hàm đếm số lượng
def DemSoLuong(x,lst):
    soluong = 0
    for y in lst:
        if x==y:
            soluong+=1
    return soluong
