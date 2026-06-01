while True:
    print("HỆ THỐNG KIỂM DUYỆT SẢN PHẨM SHOPEE")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ").strip()
    
    match choice:
        case "1":
            shop_name = input("Nhập tên shop: ")
            if len(shop_name.strip()) == 0:
                print("-> Tên shop không được bỏ trống")
                continue
                
            product_name = input("Nhập tên sản phẩm: ")
            description = input("Nhập mô tả sản phẩm: ")
            
            if len(description.strip()) == 0:
                print("-> Mô tả sản phẩm không được rỗng")
                continue
                
            category = input("Nhập danh mục sản phẩm: ")
            keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")
            
            print("\n--- BÁO CÁO THỐNG KÊ ---")
            print(f"Tên shop: {shop_name.strip()}")
            print(f"Tên sản phẩm: {product_name.strip().title()}")
            print(f"Mô tả sản phẩm: {description.strip()}")
            print(f"Độ dài mô tả sản phẩm: {len(description.strip())}")
            print(f"Danh mục sản phẩm: {category.strip().lower()}")
            
            temp_list = keywords.split(",")
            clean_keywords = ""
            count_kw = 0
            for kw in temp_list:
                if kw.strip() != "":
                    clean_keywords += kw.strip() + ", "
                    count_kw += 1
                    
            if clean_keywords.endswith(", "):
                clean_keywords = clean_keywords[:-2]
                
            print(f"Danh sách từ khóa: {clean_keywords}")
            print(f"Số lượng từ khóa tìm kiếm: {count_kw}")
            print(f"Mô tả chuyển thành chữ thường: {description.lower()}")
            print(f"Mô tả chuyển thành chữ hoa: {description.upper()}")
            
        case "2":
            shop_name_input = input("Nhập tên shop cần chuẩn hóa: ")
            if len(shop_name_input.strip()) == 0:
                print("-> Tên shop không được bỏ trống")
                continue
                
            print(f"Tên shop ban đầu: \"{shop_name_input}\"")
            
            normalized = shop_name_input.strip().lower()
            normalized = "-".join(normalized.split()) 
            
            if not normalized.startswith("shop-"):
                normalized = "shop-" + normalized
                
            print(f"Tên shop sau khi chuẩn hóa: \"{normalized}\"")
            
        case "3":
            discount_code = input("Nhập mã giảm giá: ")
            
            if len(discount_code) == 0:
                print("Lỗi: Mã giảm giá không được rỗng")
            elif " " in discount_code:
                print("Lỗi: Mã giảm giá không được chứa khoảng trắng")
            elif not (6 <= len(discount_code) <= 12):
                print("Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif not discount_code.isupper():
                print("Lỗi: Mã giảm giá phải được viết hoa toàn bộ")
            elif not discount_code.isalnum():
                print("Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif not discount_code.startswith("SALE"):
                print("Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                print("-> Mã giảm giá hợp lệ")
                print("-> Đã thêm mã vào danh sách Hashtag/Khuyến mãi.")
                
        case "4":
            desc_input = input("Nhập mô tả sản phẩm hiện tại: ")
            if len(desc_input.strip()) == 0:
                print("-> Mô tả sản phẩm không được rỗng")
                continue
                 
            find_word = input("Từ khóa cần tìm: ")
            replace_word = input("Từ khóa thay thế: ")
            
            count_word = desc_input.count(find_word)
            
            if count_word > 0:
                new_desc = desc_input.replace(find_word, replace_word)
                print(f"Số lần xuất hiện của từ khóa: {count_word}")
                print(f"Mô tả sau khi thay thế:\n{new_desc}")
            else:
                print("Không tìm thấy từ khóa cần tìm trong mô tả.")
                
        case "5":
            print("Thoát chương trình")
            break
            
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
            
            
            
            
            
            
# 1. Phân tích Input/Output:

# Dữ liệu đầu vào (Input):

# Lựa chọn menu từ người dùng (Kiểu chuỗi - String, sau đó xử lý bằng match...case).

# Dữ liệu tạo đơn hàng (Kiểu String): Tên người gửi, SĐT người gửi, Địa chỉ lấy hàng, Tên người nhận, SĐT người nhận, Địa chỉ giao hàng, Ghi chú giao hàng.

# Dữ liệu chuẩn hóa (Kiểu String): Mã đơn hàng, Từ khóa cần tìm, Từ khóa thay thế.

# Dữ liệu đầu ra (Output):

# Các chuỗi dữ liệu đã được chuẩn hóa theo đúng format nghiệp vụ (viết hoa, cắt khoảng trắng, ẩn SĐT, format mã đơn).

# Các thông báo lỗi tương ứng với 6 Bẫy dữ liệu (Edge cases) quy định trong đề bài.



# 2. Đề xuất giải pháp (Sử dụng kiến thức cơ bản & String):

# Cấu trúc điều khiển: Dùng vòng lặp vô hạn while True để hiển thị menu liên tục. Dùng match choice: ... case: để điều hướng các chức năng (giải quyết Bẫy 5 & 6 nếu gán case _: cho các đầu vào không hợp lệ).

# Biến toàn cục giả lập: Khởi tạo các biến như note = "" (ghi chú), sender_phone = "" và receiver_phone = "" ngay đầu vòng lặp hoặc trước vòng lặp để kiểm tra Bẫy 4 (Chưa nhập ghi chú nhưng đòi tìm kiếm).

# Các phương thức xử lý chuỗi (String Methods):

# strip(): Để xóa khoảng trắng thừa ở 2 đầu (chuẩn hóa tên, địa chỉ, mã đơn).

# title(): Để viết hoa chữ cái đầu mỗi từ (tên người gửi, người nhận).

# upper(), lower(): Chuyển đổi chữ hoa, chữ thường.

# count(" ") + 1: Để đếm số lượng từ trong ghi chú.

# startswith("GRAB-"): Kiểm tra tiền tố của mã đơn hàng.

# replace(" ", "-"): Thay thế khoảng trắng bằng dấu gạch ngang.

# isdigit(): Kiểm tra số điện thoại có chứa chữ cái hay không (Bẫy 2).

# Cắt chuỗi (Slicing) phone[:3] + "***" + phone[-2:]: Để ẩn số điện thoại.