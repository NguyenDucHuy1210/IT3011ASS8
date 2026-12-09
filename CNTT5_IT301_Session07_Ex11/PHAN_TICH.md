PHÂN TÍCH VÀ THIẾT KẾ: SẮP XẾP LẠI DANH SÁCH PHÁT


1. Phân tích Input và Output

Phương thức add_song(code, title):
- Đầu vào: code (str), title (str). Cả hai được xóa khoảng trắng hai đầu, code chuyển thành chữ hoa.
- Hợp lệ: thêm bài mới vào cuối trong O(1), trả về Đã thêm: MÃ - TÊN.
- Bẫy mã đã tồn tại: không thêm, trả về Bài MÃ đã có trong danh sách phát.

Phương thức insert_after(after_code, code, title):
- Đầu vào: after_code (str), code (str), title (str) sau khi chuẩn hóa.
- Hợp lệ: chèn bài mới ngay sau bài có mã after_code, trả về Đã chèn: MÃ - TÊN (sau MÃ_MỐC). Nếu after_code là bài cuối (tail) thì dời tail sang node mới.
- Bẫy 1 (mã cần chèn đã có): kiểm tra trùng trước khi tìm bài mốc, trả về Bài MÃ đã có trong danh sách phát.
- Bẫy 2 (không có bài mốc hoặc danh sách trống): không báo lỗi, giữ nguyên danh sách và trả về Không tìm thấy bài MÃ_MỐC để chèn sau.

Phương thức move_to_top(code):
- Đầu vào: code (str) sau khi chuẩn hóa.
- Hợp lệ: gỡ chính node có mã code (không tạo node mới) và đưa lên đầu danh sách, giữ nguyên size, trả về Đã đưa lên đầu: MÃ - TÊN.
- Bẫy 4 (bài ở cuối): khi đưa bài cuối lên đầu, dời tail lùi về node đứng ngay trước nó (prev) và đảm bảo tail.next là None.
- Bẫy 5 (bài đã ở đầu, kể cả chỉ có 1 bài): giữ nguyên danh sách, trả về Bài MÃ đã ở đầu danh sách phát.
- Bẫy 5 (không tìm thấy bài hoặc danh sách trống): không báo lỗi, trả về Không tìm thấy bài MÃ trong danh sách phát.

Phương thức to_lines():
- Đầu vào: không có.
- Hợp lệ: trả về list các chuỗi dạng i. MÃ - TÊN (đánh số từ 1).
- Bẫy danh sách trống: trả về ["Danh sách phát đang trống."].


2. Giải pháp thiết kế

2.1. Thứ tự gán liên kết trong insert_after
Có hai liên kết cần gán là new_node.next và anchor.next. Bắt buộc phải gán theo thứ tự:
1) new_node.next = anchor.next
2) anchor.next = new_node

Nếu gán ngược thứ tự (gán anchor.next = new_node trước):

  Trước khi chèn:
  [anchor] -> [B] -> [C]

  Nếu gán anchor.next = new_node trước:
  [anchor] -> [new_node]     [B] -> [C]   (mất đường trỏ tới [B]!)

  Sau đó chạy new_node.next = anchor.next:
  [anchor] -> [new_node] --+
                  ^        |
                  +--------+
  (new_node tự trỏ vào chính nó, tạo vòng lặp vô hạn và rơi mất toàn bộ đoạn [B] -> [C] phía sau!)

2.2. Node cần giữ trong move_to_top và hai trường hợp
Để gỡ một node current trong danh sách liên kết đơn, ta phải giữ lại node đứng ngay trước nó là prev, vì chỉ có thể đi xuôi chứ không quay ngược từ current về prev.

Trường hợp 1: Bài cần đưa lên nằm ở giữa (ví dụ đưa ZM002 lên đầu):

  Trước: head -> [ZM001 (prev)] -> [ZM002 (current)] -> [ZM003 (tail)] -> None

  Các liên kết cần sửa:
  1) prev.next = current.next    (ZM001.next trỏ sang ZM003)
  2) current.next = head         (ZM002.next trỏ sang ZM001)
  3) head = current              (head chuyển sang ZM002)

  Sau:   head -> [ZM002] -> [ZM001] -> [ZM003 (tail)] -> None

Trường hợp 2: Bài cần đưa lên nằm ở cuối (ví dụ đưa ZM003 lên đầu):

  Trước: head -> [ZM001] -> [ZM002 (prev)] -> [ZM003 (current, tail)] -> None

  Các liên kết cần sửa:
  1) prev.next = current.next    (ZM002.next thành None)
  2) tail = prev                 (lùi tail về ZM002)
  3) current.next = head         (ZM003.next trỏ sang ZM001)
  4) head = current              (head chuyển sang ZM003)

  Sau:   head -> [ZM003] -> [ZM001] -> [ZM002 (tail)] -> None


3. Các bước thuật toán (mã giả)

Thuật toán insert_after(after_code, code, title):
- Bước 1: Chuẩn hóa after_code, code, title.
- Bước 2: Nếu tìm thấy code trong danh sách thì trả về thông báo đã có.
- Bước 3: Tìm node anchor có mã after_code. Nếu không có thì trả về thông báo không tìm thấy bài mốc.
- Bước 4: Tạo new_node chứa "code - title".
- Bước 5: Gán new_node.next = anchor.next, rồi gán anchor.next = new_node.
- Bước 6: Nếu anchor là tail thì gán tail = new_node.
- Bước 7: Tăng size thêm 1 và trả về thông báo đã chèn.

Thuật toán move_to_top(code):
- Bước 1: Chuẩn hóa code.
- Bước 2: Nếu head là None thì trả về thông báo không tìm thấy.
- Bước 3: Nếu bài ở head có mã bằng code thì trả về thông báo đã ở đầu.
- Bước 4: Đặt prev = head, current = head.next; lặp khi current khác None và mã của current khác code thì dời prev = current, current = current.next.
- Bước 5: Nếu current là None thì trả về thông báo không tìm thấy.
- Bước 6: Gỡ current bằng prev.next = current.next. Nếu current là tail thì dời tail = prev.
- Bước 7: Nối current lên đầu bằng current.next = head, rồi head = current.
- Bước 8: Trả về thông báo đã đưa lên đầu.


4. Chi phí Big-O thời gian (n là số bài)

- add_song: O(n) vì cần duyệt danh sách để kiểm tra trùng mã; riêng thao tác nối node mới vào cuối nhờ có tail chỉ tốn O(1).
- insert_after: O(n) vì phải duyệt tìm trùng và tìm bài mốc anchor; riêng thao tác chèn node mới khi đã có anchor chỉ tốn O(1).
- move_to_top: O(n). Trong đó phần tìm vị trí node tốn O(n), phần gỡ node và nối lên đầu chỉ sửa vài con trỏ nên tốn O(1).
- to_lines: O(n) vì duyệt qua đúng n node để tạo danh sách các dòng hiển thị.

So với list Python:
- Ở thao tác tìm bài (trùng hoặc bài mốc), cả hai đều tốn O(n).
- Khác biệt nằm ở phần chèn giữa hoặc rút bài đưa lên đầu: list Python phải dịch chuyển hàng loạt phần tử trong mảng nên phần sửa cũng tốn O(n), còn danh sách liên kết đơn chỉ cần sửa 2 đến 4 liên kết con trỏ trong O(1).
