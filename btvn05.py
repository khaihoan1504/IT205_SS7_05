raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 " 

while True:
    print('''===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
1. Hiển thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in báo cáo kiểm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình''')
    
    choice = int(input('Nhập lựa chọn của bạn (1-4): '))
    print()
    
    match choice:
        case 1:
            print(f'{raw_batch}')
            print()
        case 2:
            print('-' *33)
            print('Mã SP | Xuất sứ | Năm SX | Serial')
            print('-' *33)
            products = raw_batch.strip().split(';')
            data_pass = len(products)
            for i in products:
                fields = [f.strip() for f in i.split('-')]
                
                product_id = fields[0].strip().upper()
                origin = fields[1].strip().upper()
                date = '20' + fields[2].strip().upper()
                serial = fields[3].strip().upper()
                
                if serial.isalpha():
                    data_pass -= 1
                    continue

                print(f'{product_id:<5} | {origin:<7} | {date:<6} | {serial}')
            print('-' *33)
            print(f'Đã giải mã thành công {data_pass} sản phẩm hợp lệ / Tổng số {len(products)} sản phẩm.')
            print()
        case 3:
            key_inp = input('Nhập 2 số cuối của Serial cần tìm: ').strip().upper()
            found = False
            products = raw_batch.strip().split(';')
            for i in products:
                fields = [f.strip() for f in i.split('-')]
                
                if key_inp in fields[3].upper()[-2:]:
                    print('-' *33)
                    print('Mã SP | Xuất sứ | Năm SX | Serial')
                    print('-' *33)
                    print(f'{fields[0]:<5} | {fields[1]:<7} | {fields[2]:<6} | {fields[3]}')
                    print('-' *33)
                    
                    found = True
            if not found:
                print('Không tìm thấy!')
                print()
        case 4:
            print('Bye bye')
            print()
            break
        case _:
            print('Nhập sai!')

# 1. Phân tích Input/Output
# Input: Một chuỗi ký tự thô (raw_batch) chứa các mã sản phẩm ngăn cách bằng dấu ;. Đối với chức năng tra 
# cứu, đầu vào là một chuỗi ký tự (đuôi serial) từ người dùng.

# Output: Hiển thị danh sách sản phẩm đã được chuẩn hóa (định dạng, viết hoa) dưới dạng bảng và thông báo 
# kết quả kiểm kê. Nếu tra cứu, trả về thông tin sản phẩm khớp hoặc thông báo không tìm thấy.

# 2. Đề xuất giải pháp
# Xử lý chuỗi: Sử dụng phương thức .strip() để xóa khoảng trắng, .split(';') để tách danh sách sản phẩm 
# và .upper() để chuẩn hóa chữ cái.

# Kiểm tra dữ liệu: Sử dụng str.isdigit() để kiểm tra Serial hợp lệ; nếu chứa ký tự chữ cái (isalpha()), 
# đánh dấu là lỗi.

# Cấu trúc dữ liệu: Sử dụng vòng lặp for để duyệt qua từng mã sản phẩm sau khi tách và in định dạng bằng 
# F-string ({:<width}) để căn chỉnh cột.
            
                    