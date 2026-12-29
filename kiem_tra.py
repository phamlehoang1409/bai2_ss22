import os
import subprocess
import sys
import time

from loc_gia import (
    add_product,
    check_price,
    filter_below,
    filter_from,
    filter_range,
    make_catalog,
    suggest_budget,
)


def check_filter_and_bounds():
    catalog = make_catalog()
    assert check_price("3.990.000") == 3990000
    assert check_price("8990000") == 8990000
    assert check_price("12.5") is None
    assert check_price("-1") is None
    assert check_price("200000001") is None

    in_range = filter_range(catalog, 3990000, 8990000)
    assert [x[1] for x in in_range] == ["NK1002", "NK1005", "NK1001", "NK1004", "NK1008"]

    assert filter_range(catalog, 4000000, 5000000) == []
    assert [x[1] for x in filter_below(catalog, 3990000)] == ["NK1007"]
    assert [x[1] for x in filter_from(catalog, 8990000)] == ["NK1004", "NK1008", "NK1003", "NK1006"]
    print("Đạt mục 1: Lọc khoảng đúng hai đầu, khoảng rỗng, dưới mức và từ mức")


def check_suggest_and_add():
    catalog = make_catalog()
    fit, over = suggest_budget(catalog, 3990000)
    assert fit[1] == "NK1005" and over[1] == "NK1001"

    fit, over = suggest_budget(catalog, 1000000)
    assert fit is None and over[1] == "NK1007"

    fit, over = suggest_budget(catalog, 50000000)
    assert fit[1] == "NK1006" and over is None

    assert suggest_budget([], 5000000) == (None, None)

    ok, pos, msg = add_product(catalog, "3.990.000", "nk1009", "Ấm siêu tốc")
    assert ok and pos == 4 and msg == "Đã thêm NK1009 ở vị trí 4"
    assert [x[1] for x in filter_range(catalog, 3990000, 3990000)] == ["NK1002", "NK1005", "NK1009"]

    ok, _, msg = add_product(catalog, "3990000", "NK1009", "Trùng")
    assert not ok and msg == "Mã sản phẩm đã có: NK1009"
    ok, _, msg = add_product(catalog, "100000", "AB1234", "Sai mã")
    assert not ok and msg == "Mã sản phẩm phải có dạng NK và 4 chữ số"
    ok, _, msg = add_product(catalog, "100000", "NK1010", "")
    assert not ok and msg == "Tên sản phẩm phải có từ 1 đến 40 ký tự"
    ok, _, msg = add_product(catalog, "-500", "NK1010", "Sai giá")
    assert not ok and msg == "Giá phải là số nguyên từ 0 đến 200000000"
    print("Đạt mục 2: Gợi ý ngân sách ở hai đầu/rỗng và thêm đúng nhóm cùng giá")


def check_performance():
    catalog = [(i * 1000, f"NK{i:06d}", f"SP {i}") for i in range(1, 100001)]
    start = time.perf_counter()
    for _ in range(1000):
        filter_range(catalog, 20000000, 20100000)
        filter_below(catalog, 5000000)
        filter_from(catalog, 95000000)
        suggest_budget(catalog, 50000000)
    elapsed = time.perf_counter() - start
    assert elapsed < 2.0
    print(f"Đạt mục 3: 4.000 truy vấn trên 100.000 sản phẩm trong {elapsed:.3f}s")


def check_cli():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    main_path = os.path.join(base_dir, "main.py")
    script_input = "\n".join([
        "1",
        "2", "1", "3.990.000", "8990000",
        "2", "1", "9000000", "3000000",
        "2", "5",
        "2", "2", "3.990.000",
        "2", "3", "12.990.000",
        "2", "4",
        "3", "1.000.000",
        "3", "30.000.000",
        "4", "3.990.000", "nk1009", "Ấm siêu tốc",
        "4", "3990000", "NK1009", "Trùng",
        "4", "abc", "NK1010", "Sai giá",
        "9",
        "5",
        "",
    ])
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        [sys.executable, main_path],
        input=script_input,
        text=True,
        encoding="utf-8",
        capture_output=True,
        env=env,
        timeout=10,
    )
    assert result.returncode == 0
    out = result.stdout
    expected_texts = [
        "1. NK1007 | Nồi chiên không dầu | 2.490.000đ",
        "8. NK1006 | Laptop văn phòng | 24.990.000đ",
        "Có 8 sản phẩm",
        "Có 5 sản phẩm",
        "Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ",
        "Lỗi: Lựa chọn lọc phải từ 1 đến 4",
        "Vừa túi tiền nhất: không có",
        "Rẻ nhất vượt ngân sách: không có",
        "Đã thêm NK1009 ở vị trí 4",
        "Lỗi: Mã sản phẩm đã có: NK1009",
        "Lỗi: Giá phải là số nguyên từ 0 đến 200000000",
    ]
    for text in expected_texts:
        assert text in out, f"Thiếu: {text}"
    print("Đạt mục 4: Chạy thử giao diện main.py")


if __name__ == "__main__":
    check_filter_and_bounds()
    check_suggest_and_add()
    check_performance()
    check_cli()
    print("Hoàn thành cả 4 mục kiểm tra")
