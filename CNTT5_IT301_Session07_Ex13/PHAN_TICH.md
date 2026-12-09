# Phân tích và thiết kế: nút "Nghe lại bài cách đây k lượt"

Nhật ký ví dụ (mục 1 của đề), đặt tên các node là N1..N5 để tiện theo dõi. Lưu ý N2 và N4 có cùng
nội dung `ZM002 - Mưa đêm` nhưng là **hai node khác nhau**:

```
head
 |
 N1                          N2               N3                    N4               N5
[ZM001 - Bình minh trên phố] -> [ZM002 - Mưa đêm] -> [ZM003 - Đường về nhà] -> [ZM002 - Mưa đêm] -> [ZM004 - Phố cũ] -> None
 k=5                          k=4              k=3                   k=2              k=1      (vị trí tính từ cuối)
```

Gọi n là số lượt nghe (số node). Node thứ k tính từ cuối là node thứ **(n − k)** tính từ đầu khi
đánh số từ 0 (N1 là vị trí 0). Ví dụ n = 5, k = 2: vị trí 3 → N4.

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_from_end_v1(head, k)` | `head: Node` hoặc `None`; `k: int` | `str`: value của node thứ k tính từ cuối. Ví dụ k = 2 → `"ZM002 - Mưa đêm"` (node N4) | **Bẫy 1** k > n (k = 6): `None`<br>**Bẫy 2** k ≤ 0: `None`<br>**Bẫy 3** `head` là `None`: `None` với mọi k; nhật ký 1 lượt: k = 1 → bài đó, k = 2 → `None`<br>**Bẫy 4**: nhật ký giữ nguyên (hàm chỉ đọc `.next`, không gán)<br>**Bẫy 5** k = n (k = 5): value của `head` → `"ZM001 - Bình minh trên phố"` |
| `kth_from_end_v2(head, k)` | Giống v1 | Giống v1 (hai hàm luôn cho cùng kết quả) | Giống v1 |
| `replay_message(head, k)` | `head: Node` hoặc `None`; `k: int` | `str`: `"Bài cách đây 2 lượt nghe: ZM002 - Mưa đêm"` | **Bẫy 3** `head` là `None` (kiểm tra **đầu tiên**, kể cả khi k không hợp lệ): `"Nhật ký nghe đang trống."`<br>**Bẫy 2** k ≤ 0: `"Số lượt phải từ 1 trở lên."`<br>**Bẫy 1** k > n: `"Không có bài cách đây 6 lượt nghe."`<br>**Bẫy 5** k = n: `"Bài cách đây 5 lượt nghe: ZM001 - Bình minh trên phố"` |

Không hàm nào ném ngoại lệ, chép nhật ký sang list/tuple/dict/chuỗi, thêm thuộc tính vào `Node`
hay gán lại bất kỳ `.next` nào.

## 2. Giải pháp 1 — Đếm độ dài rồi đi lại từ đầu (hai lượt)

Ý tưởng: Vì không có `size`, lượt duyệt thứ nhất đi từ `head` tới `None` để đếm n. Khi đã biết n,
node thứ k tính từ cuối là node cách `head` đúng (n − k) bước, nên lượt thứ hai đi lại từ `head`
(n − k) bước rồi trả về value. Nếu k < 1 hoặc k > n thì trả về `None` mà không cần đi lượt hai.

Hình minh họa (n = 5, k = 2):

```
Lượt 1 — đếm:  current đi N1 -> N2 -> N3 -> N4 -> N5 -> None     => length = 5

Lượt 2 — đi length - k = 5 - 2 = 3 bước từ head:

 N1 ---> N2 ---> N3 ---> N4 ---> N5 ---> None
 ^bước 0  ^1      ^2      ^3
                          current dừng ở N4  => "ZM002 - Mưa đêm"
```

Với k = 6: lượt 1 vẫn đếm được length = 5; vì 6 > 5 nên trả về `None`, không đi lượt 2.

Mã giả:

```
kth_from_end_v1(head, k):
    nếu k < 1: trả về None                       # bẫy 2

    length <- 0
    current <- head
    trong khi current khác None:                 # lượt 1: đếm
        length <- length + 1
        current <- current.next

    nếu k > length: trả về None                  # bẫy 1, bẫy 3 (head None => length 0)

    current <- head
    lặp (length - k) lần:                        # lượt 2: k = length => 0 bước (bẫy 5)
        current <- current.next
    trả về current.value
```

## 3. Giải pháp 2 — Hai con trỏ cách nhau k node (một lượt)

Ý tưởng: Cho con trỏ `fast` đi trước k bước; nếu `fast` gặp `None` trước khi đủ k bước thì nhật ký có
ít hơn k lượt → `None`. Sau đó đặt `slow` ở `head` và cho cả hai cùng bước một node mỗi lần. Khoảng
cách giữa chúng luôn là k, nên khi `fast` rơi ra `None` thì `slow` đứng đúng ở node thứ k tính từ cuối.

Hình minh họa (k = 2):

```
Giai đoạn 1 — fast đi trước 2 bước:
 N1 ---> N2 ---> N3 ---> N4 ---> N5 ---> None
 slow            fast

Giai đoạn 2 — cùng đi, giữ khoảng cách 2:
 N1 ---> N2 ---> N3 ---> N4 ---> N5 ---> None
         slow            fast
 N1 ---> N2 ---> N3 ---> N4 ---> N5 ---> None
                 slow            fast
 N1 ---> N2 ---> N3 ---> N4 ---> N5 ---> None
                         slow            fast (= None)  => dừng, slow ở N4 => "ZM002 - Mưa đêm"
```

Với k = 6: `fast` đi N1→N2→N3→N4→N5→None sau 5 bước; ở bước thứ 6 `fast` đã là `None` → trả về `None`.

Mã giả:

```
kth_from_end_v2(head, k):
    nếu k < 1: trả về None                       # bẫy 2

    fast <- head
    lặp k lần:                                   # giai đoạn 1: fast đi trước k bước
        nếu fast là None: trả về None            # bẫy 1, bẫy 3
        fast <- fast.next

    slow <- head
    trong khi fast khác None:                    # giai đoạn 2: cùng đi
        slow <- slow.next
        fast <- fast.next
    trả về slow.value                            # k = n => vòng lặp không chạy, slow = head (bẫy 5)
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 (đếm rồi đi lại) | Giải pháp 2 (hai con trỏ) |
|---|---|---|
| Thời gian (Big-O) | O(n): n bước đếm + (n − k) bước đi lại | O(n): `fast` đi n bước, `slow` đi (n − k) bước |
| Bộ nhớ dùng thêm (Big-O) | O(1): `length`, `current` | O(1): `fast`, `slow` |
| Số lượt duyệt qua nhật ký | **2 lượt** (lượt đếm đi hết nhật ký, lượt 2 đi lại từ đầu) | **1 lượt**: hai con trỏ cùng tiến trong một vòng duyệt; mỗi node chỉ bị `fast` đi qua một lần |
| Dễ đọc, dễ bảo trì | Rất dễ: hai bước quen thuộc (đếm, đi tới vị trí), công thức n − k rõ ràng | Hơi khó hơn lúc đầu: phải hiểu bất biến "slow cách fast k node"; nhưng code ngắn, chú thích một câu là đủ |
| Phù hợp với bối cảnh | Đúng ràng buộc (không chép, không sửa). Nhưng phải quay lại đầu nhật ký sau khi đi hết một lần, nên chỉ dùng được khi nhật ký có thể duyệt lại từ `head` | Đúng ràng buộc, không cần biết trước độ dài, chỉ cần đi tới cuối một lần; vẫn dùng được nếu nhật ký được nhận dần từ máy chủ và chỉ đọc được một lần |

Ghi chú công bằng: tổng số lần bước con trỏ của hai cách gần như bằng nhau (v1: 2n − k, v2: 2n − k).
Khác biệt thật nằm ở số lượt duyệt và cách nhìn bài toán, không phải ở Big-O.

**Giải pháp được chọn cho `replay_message`: Giải pháp 2 (hai con trỏ).** Lý do, dựa trên bảng:

1. **Một lượt duyệt thay vì hai** (tiêu chí 3). Đề nhấn mạnh ứng dụng "không biết trước nhật ký dài
   bao nhiêu" và nhật ký có thể tới hàng nghìn lượt. Giải pháp 2 không cần biết n và không phải quay về
   `head` để đi lại, nên phù hợp với bối cảnh hơn (tiêu chí 5).
2. **Không thua ở chi phí** (tiêu chí 1, 2): cùng O(n) thời gian, cùng O(1) bộ nhớ, nên không đánh đổi
   gì về hiệu năng.
3. **Bất lợi về độ dễ đọc nhỏ** (tiêu chí 4): khắc phục bằng chú thích ý tưởng ở đầu hàm và hai giai
   đoạn tách rõ trong code.

Giải pháp 1 vẫn được giữ trong `kth_from_end_v1` làm bản đối chứng: test `test_hai_giai_phap_cho_cung_ket_qua`
so sánh hai hàm trên mọi n từ 0 đến 7 và mọi k từ −1 đến n + 2.

`replay_message` kiểm tra theo thứ tự: `head is None` → `k < 1` → gọi `kth_from_end_v2` → kết quả `None`
nghĩa là k > n. Nhờ vậy nhật ký trống luôn báo "Nhật ký nghe đang trống." kể cả khi k không hợp lệ.

## 5. Chạy tay

Nhật ký: N1 `ZM001 - Bình minh trên phố`, N2 `ZM002 - Mưa đêm`, N3 `ZM003 - Đường về nhà`,
N4 `ZM002 - Mưa đêm`, N5 `ZM004 - Phố cũ`.

### Giải pháp 1, k = 2

| Bước | Giá trị các biến |
|---|---|
| 0 | k = 2 ≥ 1 → tiếp tục. `length = 0`, `current = N1` |
| 1 (đếm) | `current = N1` ≠ None → `length = 1`, `current = N2` |
| 2 (đếm) | `length = 2`, `current = N3` |
| 3 (đếm) | `length = 3`, `current = N4` |
| 4 (đếm) | `length = 4`, `current = N5` |
| 5 (đếm) | `length = 5`, `current = None` → hết lượt 1 |
| 6 | k = 2 ≤ length = 5 → tiếp tục. Số bước đi lại = 5 − 2 = 3. `current = N1` |
| 7 (đi lại, bước 1/3) | `current = N2` |
| 8 (đi lại, bước 2/3) | `current = N3` |
| 9 (đi lại, bước 3/3) | `current = N4` |
| 10 | Trả về `N4.value` = `"ZM002 - Mưa đêm"` ✔ |

### Giải pháp 1, k = 6

| Bước | Giá trị các biến |
|---|---|
| 0 | k = 6 ≥ 1 → tiếp tục. `length = 0`, `current = N1` |
| 1 (đếm) | `length = 1`, `current = N2` |
| 2 (đếm) | `length = 2`, `current = N3` |
| 3 (đếm) | `length = 3`, `current = N4` |
| 4 (đếm) | `length = 4`, `current = N5` |
| 5 (đếm) | `length = 5`, `current = None` → hết lượt 1 |
| 6 | k = 6 > length = 5 → trả về `None` ✔ (không đi lượt 2, không báo lỗi) |

### Giải pháp 2, k = 2

| Bước | Giá trị các biến |
|---|---|
| 0 | k = 2 ≥ 1 → tiếp tục. `fast = N1` |
| 1 (fast đi trước, lần 1/2) | `fast = N1` ≠ None → `fast = N2` |
| 2 (fast đi trước, lần 2/2) | `fast = N2` ≠ None → `fast = N3` |
| 3 | `slow = N1`, `fast = N3` (cách nhau 2 node) |
| 4 (cùng đi) | `fast = N3` ≠ None → `slow = N2`, `fast = N4` |
| 5 (cùng đi) | `slow = N3`, `fast = N5` |
| 6 (cùng đi) | `slow = N4`, `fast = None` |
| 7 | `fast` là None → dừng. Trả về `N4.value` = `"ZM002 - Mưa đêm"` ✔ |

### Giải pháp 2, k = 6

| Bước | Giá trị các biến |
|---|---|
| 0 | k = 6 ≥ 1 → tiếp tục. `fast = N1` |
| 1 (lần 1/6) | `fast = N1` ≠ None → `fast = N2` |
| 2 (lần 2/6) | `fast = N3` |
| 3 (lần 3/6) | `fast = N4` |
| 4 (lần 4/6) | `fast = N5` |
| 5 (lần 5/6) | `fast = N5` ≠ None → `fast = None` |
| 6 (lần 6/6) | `fast` là None trước khi đi bước thứ 6 → trả về `None` ✔ (nhật ký ít hơn 6 lượt) |

### Kiểm tra lệch một đơn vị (bẫy 5), cả hai giải pháp

| k | Giải pháp 1 | Giải pháp 2 | Kết quả |
|---|---|---|---|
| 4 | length = 5, đi 1 bước → N2 | fast đi 4 bước tới N5; cùng đi 1 lần → slow = N2, fast = None | `ZM002 - Mưa đêm` (N2) |
| 5 | length = 5, đi 0 bước → N1 | fast đi 5 bước tới None; vòng cùng đi không chạy → slow = N1 | `ZM001 - Bình minh trên phố` (N1 = head) |
| 6 | 6 > 5 → None | fast là None ở lần thứ 6 → None | `None` |
