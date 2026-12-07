
PHÂN TÍCH BÀI TẬP RIDEQUEUE

1. PHÂN TÍCH LỖI LEGACY CODE

Ban đầu hàng chờ rỗng:

    []

Sau từng thao tác:

| Thao tác | Nội dung hàng |
|---|---|
| Khởi tạo | [] |
| join YC01 | [YC01] |
| join YC02 | [YC01, YC02] |
| join YC03 | [YC01, YC02, YC03] |
| join YC04 | [YC01, YC02, YC03, YC04] |
| serve lần 1 | [YC01, YC02, YC03] |
| serve lần 2 | [YC01, YC02] |

Lỗi nằm ở phương thức:

    return self._items.pop()

pop() mặc định lấy phần tử cuối danh sách. Vì vậy YC04 và YC03 được phục vụ trước, trái với quy định FIFO.

2. SỬA PHƯƠNG THỨC SERVE()

Sử dụng:

    def serve(self):
        if not self._items:
            return None
        return self._items.pop(0)

Giải thích:

- Kiểm tra hàng rỗng trước để tránh IndexError.
- pop(0) lấy phần tử đầu tiên.
- Đảm bảo người đến trước được phục vụ trước.

Độ phức tạp:

- pop(0): O(n).
- Với 300 người: cần dịch chuyển tối đa 299 phần tử.
- Với 200.000 người: có thể phải dịch chuyển 199.999 phần tử.

Do đó, list phù hợp với bài tập nhưng không tối ưu khi hàng chờ rất lớn.

3. SỬA PHƯƠNG THỨC POSITION()

Code cũ:

    return self._items.index(code)

Nguyên nhân:

- List đếm chỉ số từ 0.
- Người dùng cần số thứ tự bắt đầu từ 1.
- Nếu không tìm thấy mã, index() gây ValueError.

Code sửa:

    def position(self, code):
        if code not in self._items:
            return None
        return self._items.index(code) + 1

Độ phức tạp:

- Trường hợp tốt nhất: O(1).
- Trường hợp xấu nhất: O(n).
- Có thể phải duyệt toàn bộ danh sách để tìm mã.
- Nếu mã không tồn tại, thao tác kiểm tra cũng duyệt toàn bộ danh sách.

4. SỬA PHƯƠNG THỨC CANCEL()

Code cũ:

    self._items.remove(code)
    return True

Nguyên nhân:

Nếu mã không tồn tại, remove() gây ValueError.

Code sửa:

    def cancel(self, code):
        if code not in self._items:
            return False
        self._items.remove(code)
        return True

Độ phức tạp:

- Trường hợp xấu nhất: O(n).
- Kiểm tra mã có tồn tại.
- Nếu tồn tại, remove() tìm và xóa phần tử.
- Nếu không tồn tại, trả về False.

5. BỐN BỘ DỮ LIỆU KIỂM THỬ

Test 1: Hàng rỗng

Dữ liệu:

    q = RideQueue()

Kết quả mong đợi:

    q.serve() = None
    q.size() = 0

Test 2: Hủy mã không có trong hàng

Dữ liệu:

    q.join("YC01")
    q.cancel("YC09")

Kết quả mong đợi:

    False
    size() = 1

Test 3: Mã đứng đầu

Dữ liệu:

    YC01, YC02

Kết quả mong đợi:

    position("YC01") = 1

Test 4: Mã đứng cuối

Dữ liệu:

    YC01, YC02, YC03

Kết quả mong đợi:

    position("YC03") = 3

6. KẾT QUẢ CHẠY CHƯƠNG TRÌNH

Lệnh chạy:

    python hang_cho.py

Kết quả:

    Phục vụ: YC01 YC02
    Vị trí của YC04: 2
    Vị trí của YC09: None
    Hủy YC03: True | hủy YC09: False
    Phục vụ: YC04 | tiếp: None | còn lại: 0

7. KẾT LUẬN

- Sử dụng FIFO để đảm bảo công bằng trong hàng chờ.
- Dùng pop(0) để phục vụ người đứng đầu.
- Dùng index() + 1 để trả số thứ tự chính xác.
- Kiểm tra trước khi remove() để tránh ValueError.
- Kiểm tra hàng rỗng trước khi serve() để tránh IndexError.
- Các thao tác position và cancel có độ phức tạp O(n) trong trường hợp xấu nhất.
