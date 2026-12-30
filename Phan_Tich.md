Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

1. Input / Output
- Hàm: window_totals
Đầu vào (kiểu dữ liệu): nightly (list số nguyên), k (int)
Trả về khi hợp lệ: List tổng giá của tất cả kỳ nghỉ k đêm liên tiếp
Trả về trong các bẫy:
    k lớn hơn số đêm hoặc bảng giá rỗng: []
    k <= 0: ValueError("số đêm phải lớn hơn 0")
    k = 1: trả về bảng giá ban đầu
    k = số đêm: trả về list có một tổng giá

- Hàm: cheapest_stay
Đầu vào (kiểu dữ liệu): nightly (list số nguyên), k (int)
Trả về khi hợp lệ: Tuple (ngày nhận phòng, tổng giá) của kỳ nghỉ rẻ nhất
Trả về trong các bẫy:
    Không có kỳ nghỉ: None
    Nhiều kỳ nghỉ cùng giá thấp nhất: chọn ngày sớm nhất
    k <= 0: báo ValueError

- Hàm: stays_within
Đầu vào (kiểu dữ liệu): nightly (list số nguyên), k (int), budget (int)
Trả về khi hợp lệ: List ngày nhận phòng có tổng giá không vượt ngân sách
Trả về trong các bẫy:
    Không có kỳ nghỉ hoặc không có ngày vừa ngân sách: []
    Tổng giá bằng ngân sách vẫn được tính
    k <= 0: báo ValueError

- Hàm: stay_report
Đầu vào (kiểu dữ liệu): nightly (list số nguyên), k (int), budget (int)
Trả về khi hợp lệ: Hai dòng thông báo về kỳ nghỉ rẻ nhất và các ngày vừa ngân sách
Trả về trong các bẫy:
    k lớn hơn số đêm: thông báo bảng giá không đủ số đêm
    k <= 0: báo lỗi số đêm phải lớn hơn 0
    Không có ngày vừa ngân sách: ghi "nhận ngày không có ngày nào" 
		
2. Quy trình bốn bước
- Cách 1: Tính lại tổng giá từ đầu cho từng kỳ nghỉ bằng cách cộng k đêm
Phần lặp thừa: Hai kỳ nghỉ liên tiếp có k - 1 đêm giống nhau
- Cách 2: Dùng cửa sổ trượt, chỉ cộng đêm mới và trừ đêm cũ
Đối chiếu: So sánh kết quả với cách tính lại để đảm bảo tổng giá chính xác

3. Giải thuật window_totals và lưu đồ
- B1: Kiểm tra k, nếu k <= 0 thì báo ValueError
- B2: Kiểm tra số đêm, nếu k > n thì trả về []
- B3: Tính tổng k đêm đầu tiên
- B4: Thêm tổng đầu tiên vào danh sách kết quả
- B5: Duyệt các đêm tiếp theo
- B6: Cộng đêm mới, trừ đêm cũ để cập nhật tổng
- B7: Thêm tổng mới vào danh sách kết quả
- B8: Trả về danh sách kết quả

4. Chạy tay k = 3
- i	: 3, 4, 5, 6, 7
Thêm nightly[i] : 600, 500, 700, 800, 900
Bớt nightly[i - 3]: 900, 800, 700, 600, 500
Tổng mới : 2100, 1800, 1800, 2000, 2400
Ngày nhận phòng  : 1, 2, 3, 4, 5

5. Bộ dữ liệu thử
- Đầu vào : nightly = [900, 800, 700, 600, 500, 700, 800, 900], k = 3, budget = 2500
Kết quả mong đợi : Ngày 3 có tổng 1800; các ngày vừa ngân sách: 0, 1, 2, 3, 4, 5
Kết quả chạy thật : Đúng như kết quả mong đợi

6. Độ phức tạp, số phép cộng
- - Tính lại từ đầu: O(n x k), khoảng 540.000 phép cộng
- Cửa sổ trượt: O(n), khoảng 10 phép cộng và 5 phép trừ với ví dụ trên
- Với n = 365.000, k = 90.000: Cách tính lại khoảng 24,84 tỷ phép cộng; cửa sổ trượt khoảng 364.999 phép cộng
