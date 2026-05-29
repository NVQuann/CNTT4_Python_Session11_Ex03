"""
input:
- người dùng nhập lựa chọn menu
-nhập mã sp, tên sp, giá và số lượng

output:
-hiển thị danh sách sản phẩm
-thêm / cập nhật / xóa sản phẩm hoặc báo lỗi

giải pháp:
- dùng list chứa dictionary để quản lý sản phẩm
- dùng strip() và upper() để chuẩn hóa mã SP
- kiểm tra mã trùng bằng vòng lặp
- dùng isdigit() để kiểm tra giá và số lượng
"""

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:

    choice = int(input("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
Lựa chọn của bạn: """))

    match choice:
        case 1:
            if product_list == []:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")

                for i, product in enumerate(product_list):
                    print(
                        f"{i + 1}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Số lượng: {product['quantity']}"
                    )

        case 2:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()
            price = input("Nhập giá sản phẩm: ").strip()
            quantity = input("Nhập số lượng sản phẩm: ").strip()
            is_duplicate = False

            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sản phẩm bị trùng.")
                continue

            if not price.isdigit() or int(price) <= 0:
                print("Giá không hợp lệ.")
                continue

            if not quantity.isdigit() or int(quantity) <= 0:
                print("Số lượng không hợp lệ.")
                continue

            new_product = {"product_id": product_id,"product_name": product_name,"price": int(price),"quantity": int(quantity)}

            product_list.append(new_product)

            print("Thêm sản phẩm thành công.")
        case 3:
            update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

            found = False

            for product in product_list:

                if product["product_id"] == update_id:
                    found = True

                    new_name = input("Nhập tên mới: ").strip()
                    new_price = input("Nhập giá mới: ").strip()
                    new_quantity = input("Nhập số lượng mới: ").strip()

                    if not new_price.isdigit() or int(new_price) <= 0:
                        print("Giá không hợp lệ.")
                        break

                    if not new_quantity.isdigit() or int(new_quantity) <= 0:
                        print("Số lượng không hợp lệ.")
                        break

                    product["product_name"] = new_name
                    product["price"] = int(new_price)
                    product["quantity"] = int(new_quantity)

                    print("Cập nhật sản phẩm thành công.")
                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
        case 4:
            delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

            found = False
            for i, product in enumerate(product_list):

                if product["product_id"] == delete_id:
                    del product_list[i]
                    found = True

                    print("Xóa sản phẩm thành công.")
                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")

        case 5:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")