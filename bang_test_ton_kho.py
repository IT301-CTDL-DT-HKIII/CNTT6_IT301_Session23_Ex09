"""Bảng test cho hàm lọc hàng sắp hết trên KiotViet, và công cụ đánh giá một bảng test."""

GROUPS = ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def low_stock(stock, threshold):
    """Có sẵn. Bản đúng: list mã hàng có tồn nhỏ hơn threshold, theo mã tăng dần; stock là list (mã, tồn)."""
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v1(stock, threshold):
    """Có sẵn. Bản lỗi 1."""
    return sorted(code for code, quantity in stock if quantity <= threshold)


def low_stock_v2(stock, threshold):
    """Có sẵn. Bản lỗi 2."""
    return [code for code, quantity in stock if quantity < threshold]


def low_stock_v3(stock, threshold):
    """Có sẵn. Bản lỗi 3."""
    if min(quantity for code, quantity in stock) >= threshold:
        return []
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v4(stock, threshold):
    """Có sẵn. Bản lỗi 4."""
    return sorted(code for code, quantity in stock if 0 < quantity < threshold)


BUGGY = [low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4]
WEAK = [(([("SP01", 2), ("SP02", 9)], 5), ["SP01"]), (([("SP01", 1), ("SP02", 3), ("SP03", 8)], 4), ["SP01", "SP02"])]

CASES = [
    (([], 5), []),
    (([("A", 1)], 5), ["A"]),
    (([("A", 5)], 5), []),
    (([("B", 0), ("A", 1)], 5), ["A", "B"]),
    (([("A", 6), ("B", 6)], 5), []),
]


def groups_of(case):
    """Các nhóm biên mà một dòng ((stock, threshold), expected) thuộc về, theo thứ tự của GROUPS."""
    (stock, threshold), expected = case
    has_duplicate = False
    quantities = set()
    ascending = True
    descending = True
    for index in range(len(stock)):
        code, quantity = stock[index]
        if quantity in quantities:
            has_duplicate = True
        quantities.add(quantity)
        if index > 0:
            previous_code = stock[index - 1][0]
            if previous_code > code:
                ascending = False
            if previous_code < code:
                descending = False
    groups = []
    if len(stock) == 0:
        groups.append(GROUPS[0])
    if len(stock) == 1:
        groups.append(GROUPS[1])
    if has_duplicate:
        groups.append(GROUPS[2])
    if len(stock) >= 2 and (ascending or descending):
        groups.append(GROUPS[3])
    if stock and not expected:
        groups.append(GROUPS[4])
    return groups


def missing_groups(cases):
    """Các nhóm biên chưa có dòng nào trong bảng, theo thứ tự của GROUPS."""
    present = set()
    for case in cases:
        for group in groups_of(case):
            present.add(group)
    return [group for group in GROUPS if group not in present]


def first_kill(cases, func):
    """Số thứ tự (từ 1) của dòng đầu tiên làm func trả khác kết quả mong đợi hoặc báo lỗi; không có thì None."""
    for index, case in enumerate(cases, 1):
        (stock, threshold), expected = case
        try:
            actual = func(stock[:], threshold)
            if actual != expected:
                return index
        except Exception:
            return index
    return None


def table_report(cases, reference, buggy):
    """Các dòng đánh giá bảng test: bản đúng, nhóm còn thiếu, từng bản lỗi bị bắt ở dòng nào."""
    wrong = first_kill(cases, reference)
    if wrong is None:
        lines = [f"{len(cases)} dòng, bản đúng: đạt cả"]
    else:
        lines = [f"{len(cases)} dòng, bản đúng: sai ở dòng {wrong}"]
    missing = missing_groups(cases)
    lines.append("nhóm còn thiếu: " + (", ".join(missing) if missing else "không"))
    for number, func in enumerate(buggy, 1):
        killed = first_kill(cases, func)
        result = "LỌT" if killed is None else f"bị bắt ở dòng {killed}"
        lines.append(f"bản lỗi {number}: {result}")
    return lines


if __name__ == "__main__":
    print("Bảng của đồng nghiệp:")
    for line in table_report(WEAK, low_stock, BUGGY):
        print(" ", line)
    print("Bảng của bạn:")
    for line in table_report(CASES, low_stock, BUGGY):
        print(" ", line)
