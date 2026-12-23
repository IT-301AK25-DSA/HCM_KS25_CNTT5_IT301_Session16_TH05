"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code: str, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code_clean = code.strip().upper()
    name_clean = name.strip()

    if len(code_clean) != 6 or not code_clean.startswith("DMX") or not code_clean[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for p in products:
        if p[0].upper() == code_clean:
            raise ValueError(f"Mã đã có: {code_clean}")

    if name_clean == "":
        raise ValueError("Tên sản phẩm không được để trống")

    try:
        price = int(price_text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    if not 10 <= price <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    new_product = [code_clean, name_clean, price]
    products.append(new_product)

    return code_clean


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    arr = products[:]
    count = 0

    if algorithm == "selection":
        for i in range(len(arr) - 1):
            min_index = i
            for j in range(i + 1, len(arr)):
                count += 1
                if arr[j][2] < arr[min_index][2] or (
                    arr[j][2] == arr[min_index][2] and arr[j][0] < arr[min_index][0]
                ):
                    min_index = j
            arr[i], arr[min_index] = arr[min_index], arr[i]
        return arr, count

    elif algorithm == "bubble":
        for i in range(len(arr) - 1):
            swapped = False
            for j in range(len(arr) - 1 - i):
                count += 1
                if arr[j][2] > arr[j + 1][2] or (
                    arr[j][2] == arr[j + 1][2] and arr[j][0] > arr[j + 1][0]
                ):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr, count

    else:
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0:
                count += 1
                if key[2] < arr[j][2] or (key[2] == arr[j][2] and key[0] < arr[j][0]):
                    arr[j + 1] = arr[j]
                    j -= 1
                else:
                    break
            arr[j + 1] = key
        return arr, count


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rows = []
    for n in sizes:
        rng = random.Random(5)
        products = []
        for k in range(n):
            code = "DMX%03d" % rng.randrange(1000)
            name = "Sản phẩm " + str(k + 1)
            price = rng.randrange(10, 100001)
            products.append([code, name, price])

        ms_selection = timeit.timeit(lambda: sort_products(products, "selection"), number=1) * 1000
        ms_bubble = timeit.timeit(lambda: sort_products(products, "bubble"), number=1) * 1000
        ms_insertion = timeit.timeit(lambda: sort_products(products, "insertion"), number=1) * 1000
        rows.append((n, ms_selection, ms_bubble, ms_insertion))
    return rows
