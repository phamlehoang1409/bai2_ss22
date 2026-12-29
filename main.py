from loc_gia import (
    add_product,
    check_price,
    filter_below,
    filter_from,
    filter_range,
    format_price,
    make_catalog,
    suggest_budget,
)


def print_menu():
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def format_item(item):
    price, code, name = item
    return f"{code} | {name} | {format_price(price)}"


def print_catalog(rows):
    for i, item in enumerate(rows, start=1):
        print(f"{i}. {format_item(item)}")
    print(f"Có {len(rows)} sản phẩm")


def handle_filter(catalog):
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    try:
        sub_choice = input("Chọn cách lọc (1-4): ").strip()
    except EOFError:
        return
    if sub_choice == "4":
        return
    if sub_choice not in ("1", "2", "3"):
        print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
        return
    if sub_choice == "1":
        try:
            raw_low = input("Giá từ: ")
            raw_high = input("Giá đến: ")
        except EOFError:
            return
        low = check_price(raw_low)
        high = check_price(raw_high)
        if low is None or high is None:
            print("Lỗi: Giá phải là số nguyên từ 0 đến 200000000")
            return
        if low > high:
            print(f"Lỗi: Khoảng giá không hợp lệ: {format_price(low)} - {format_price(high)}")
            return
        print_catalog(filter_range(catalog, low, high))
    elif sub_choice == "2":
        try:
            raw_limit = input("Dưới mức giá: ")
        except EOFError:
            return
        limit = check_price(raw_limit)
        if limit is None:
            print("Lỗi: Giá phải là số nguyên từ 0 đến 200000000")
            return
        print_catalog(filter_below(catalog, limit))
    elif sub_choice == "3":
        try:
            raw_min = input("Từ mức giá: ")
        except EOFError:
            return
        min_price = check_price(raw_min)
        if min_price is None:
            print("Lỗi: Giá phải là số nguyên từ 0 đến 200000000")
            return
        print_catalog(filter_from(catalog, min_price))


def main():
    catalog = make_catalog()
    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        if choice == "1":
            print_catalog(catalog)
        elif choice == "2":
            handle_filter(catalog)
        elif choice == "3":
            try:
                raw_budget = input("Ngân sách: ")
            except EOFError:
                break
            budget = check_price(raw_budget)
            if budget is None:
                print("Lỗi: Giá phải là số nguyên từ 0 đến 200000000")
            else:
                best_fit, next_over = suggest_budget(catalog, budget)
                fit_text = format_item(best_fit) if best_fit is not None else "không có"
                over_text = format_item(next_over) if next_over is not None else "không có"
                print(f"Vừa túi tiền nhất: {fit_text}")
                print(f"Rẻ nhất vượt ngân sách: {over_text}")
        elif choice == "4":
            try:
                raw_price = input("Giá: ")
                raw_code = input("Mã sản phẩm: ")
                raw_name = input("Tên sản phẩm: ")
            except EOFError:
                break
            ok, _, message = add_product(catalog, raw_price, raw_code, raw_name)
            if ok:
                print(message)
            else:
                print(f"Lỗi: {message}")
        elif choice == "5":
            print("Đã thoát chương trình")
            break
        else:
            print("Lỗi: Vui lòng chọn từ 1 đến 5")
        print()


if __name__ == "__main__":
    main()
