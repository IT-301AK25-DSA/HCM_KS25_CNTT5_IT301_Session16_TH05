"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ")

        match(choice):
            case "1":
                print("1. Selection sort")
                print("2. Bubble sort")
                print("3. Insertion sort")

                choose = input("Chọn thuật toán (1-3): ")
                if choose == "1":
                    result = sort_products(products, ALGORITHMS[0])
                elif choose == "2":
                    result = sort_products(products, ALGORITHMS[1])
                elif choose == "3":
                    result = sort_products(products, ALGORITHMS[2])
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                    continue

                for product in result[0]:
                    print(f"{product[0]} | {product[1]} | {product[2]} nghìn")
                print(f"Số phép so sánh: {result[1]}")

            case "2":
                try:
                    code_saw = input("Mã sản phẩm: ")
                    name_saw = input("Tên sản phẩm: ")
                    price_saw = input("Giá (nghìn đồng): ")

                    new_code = add_product(products, code_saw, name_saw, price_saw)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue

                print(f"Đã thêm {new_code}")

            case "3":
                rows = bench([500, 1000, 2000])
                print("n | selection (ms) | bubble (ms) | insertion (ms)")
                for row in rows:
                    print(f"{row[0]} | {row[1]:.1f} | {row[2]:.1f} | {row[3]:.1f}")

            case "4":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
