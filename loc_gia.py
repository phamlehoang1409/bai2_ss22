from bisect import bisect_left


def make_catalog():
    return [
        (2490000, "NK1007", "Nồi chiên không dầu"),
        (3990000, "NK1002", "Máy lọc không khí"),
        (3990000, "NK1005", "Lò vi sóng"),
        (6490000, "NK1001", "Máy giặt 8kg"),
        (8990000, "NK1004", "Tủ lạnh 300L"),
        (8990000, "NK1008", "Điều hòa 1HP"),
        (12990000, "NK1003", "Tivi 55 inch"),
        (24990000, "NK1006", "Laptop văn phòng"),
    ]


def format_price(price):
    return f"{price:,}".replace(",", ".") + "đ"


def check_price(raw_price):
    if isinstance(raw_price, bool):
        return None
    if isinstance(raw_price, int):
        price = raw_price
    elif isinstance(raw_price, str):
        text = raw_price.strip()
        if not text:
            return None
        if "." in text:
            parts = text.split(".")
            if len(parts[0]) < 1 or not parts[0].isascii() or not parts[0].isdigit():
                return None
            for part in parts[1:]:
                if len(part) != 3 or not part.isascii() or not part.isdigit():
                    return None
            price = int("".join(parts))
        else:
            if not text.isascii() or not text.isdigit():
                return None
            price = int(text)
    else:
        return None
    if 0 <= price <= 200000000:
        return price
    return None


def normalize_code(raw_code):
    if not isinstance(raw_code, str):
        return None
    code = raw_code.strip().upper()
    if len(code) == 6 and code.startswith("NK") and code[2:].isascii() and code[2:].isdigit():
        return code
    return None


def filter_range(catalog, low_price, high_price):
    start = bisect_left(catalog, (low_price,))
    end = bisect_left(catalog, (high_price + 1,))
    return catalog[start:end]


def filter_below(catalog, limit_price):
    end = bisect_left(catalog, (limit_price,))
    return catalog[:end]


def filter_from(catalog, min_price):
    start = bisect_left(catalog, (min_price,))
    return catalog[start:]


def suggest_budget(catalog, budget):
    idx = bisect_left(catalog, (budget + 1,))
    best_fit = catalog[idx - 1] if idx > 0 else None
    next_over = catalog[idx] if idx < len(catalog) else None
    return best_fit, next_over


def add_product(catalog, raw_price, raw_code, raw_name):
    price = check_price(raw_price)
    if price is None:
        return False, -1, "Giá phải là số nguyên từ 0 đến 200000000"
    code = normalize_code(raw_code)
    if code is None:
        return False, -1, "Mã sản phẩm phải có dạng NK và 4 chữ số"
    for item in catalog:
        if item[1] == code:
            return False, -1, f"Mã sản phẩm đã có: {code}"
    name = raw_name.strip() if isinstance(raw_name, str) else ""
    if not (1 <= len(name) <= 40):
        return False, -1, "Tên sản phẩm phải có từ 1 đến 40 ký tự"
    new_item = (price, code, name)
    idx = bisect_left(catalog, new_item)
    catalog.insert(idx, new_item)
    return True, idx + 1, f"Đã thêm {code} ở vị trí {idx + 1}"
