"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError("số đêm phải lớn hơn 0")."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)

    # Không đủ số đêm để tạo kỳ nghỉ
    if k > n:
        return []

    totals = []

    # Tính tổng cửa sổ đầu tiên
    total = 0
    for i in range(k):
        total += nightly[i]

    totals.append(total)

    # Trượt cửa sổ sang phải
    for i in range(k, n):
        # Cộng đêm mới và trừ đêm cũ
        total = total + nightly[i] - nightly[i - k]
        totals.append(total)

    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất, bằng giá thì lấy ngày sớm nhất; không có kỳ nào thì None."""
    totals = window_totals(nightly, k)

    if not totals:
        return None

    cheapest_day = 0
    cheapest_price = totals[0]

    for day in range(1, len(totals)):
        # Chỉ chọn khi giá thấp hơn để giữ ngày sớm nhất nếu bằng giá
        if totals[day] < cheapest_price:
            cheapest_price = totals[day]
            cheapest_day = day

    return (cheapest_day, cheapest_price)


def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt budget."""
    totals = window_totals(nightly, k)

    # Lấy những ngày có tổng giá không vượt ngân sách
    days = []

    for day, total in enumerate(totals):
        if total <= budget:
            days.append(day)

    return days


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)

    if k > n:
        return [f"{k} đêm: bảng giá chỉ có {n} đêm"]

    cheapest = cheapest_stay(nightly, k)
    days = stays_within(nightly, k, budget)

    day, price = cheapest

    line1 = f"{k} đêm rẻ nhất: nhận ngày {day}, tổng {price}"

    if days:
        day_text = ", ".join(map(str, days))
    else:
        day_text = "không có ngày nào"

    line2 = f"Vừa ngân sách {budget}: nhận ngày {day_text}"

    return [line1, line2]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)