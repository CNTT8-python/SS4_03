x = None
y = None 
so_luong = int(input("Nhập số lượng hóa đơn trong ca: "))

for i in range(1, so_luong + 1):
    tien = int(input(f"Nhập giá trị hóa đơn thứ {i}: ")) # Đổi sang int và sửa chữ "thứ"
    
    if i == 1: 
        x = tien
        y = tien 
    else: 
        if tien > x:
            x = tien
        if tien < y:
            y = tien

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {x} VND")
print(f"Hóa đơn có giá trị thấp nhất: {y} VND")