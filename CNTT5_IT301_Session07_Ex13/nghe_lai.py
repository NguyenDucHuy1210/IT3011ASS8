"""Nghe lại bài cách đây k lượt: nhật ký nghe là danh sách liên kết đơn, chỉ có node đầu (bài nghe sớm nhất)."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build_log(values):
    """Có sẵn: tạo nhật ký nghe từ một list chuỗi, trả về node đầu (None nếu list rỗng)."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def kth_from_end_v1(head, k):
    """Giải pháp 1 — đếm rồi đi lại (hai lượt duyệt).

    Ý tưởng: lượt 1 đi từ head tới None để đếm số lượt nghe n. Node thứ k tính từ cuối
    chính là node thứ (n - k) tính từ đầu (đánh số từ 0), nên lượt 2 đi lại từ head
    đúng (n - k) bước. Chỉ dùng vài biến đếm: bộ nhớ thêm O(1), thời gian O(n).
    """
    # Bẫy 2: k bằng 0 hoặc âm thì không có bài nào để mở lại.
    if k < 1:
        return None

    # Lượt 1: đếm số node (head là None thì length giữ nguyên 0).
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next

    # Bẫy 1 và bẫy 3: k vượt quá số lượt nghe (kể cả nhật ký trống).
    if k > length:
        return None

    # Lượt 2: đi (length - k) bước từ head; k == length thì đứng yên ở head (bẫy 5).
    current = head
    for _ in range(length - k):
        current = current.next
    return current.value


def kth_from_end_v2(head, k):
    """Giải pháp 2 — hai con trỏ cách nhau k node (một lượt duyệt).

    Ý tưởng: cho con trỏ fast đi trước k bước. Sau đó fast và slow (xuất phát từ head)
    cùng bước một node mỗi lần; khi fast rơi ra None thì slow cách cuối đúng k node,
    tức slow là node cần tìm. Không cần biết trước độ dài; bộ nhớ thêm O(1), thời gian O(n).
    """
    # Bẫy 2: k bằng 0 hoặc âm.
    if k < 1:
        return None

    # Cho fast đi trước k bước. Nếu hết nhật ký trước khi đủ k bước
    # thì nhật ký có ít hơn k lượt (bẫy 1, và bẫy 3 khi head là None).
    fast = head
    for _ in range(k):
        if fast is None:
            return None
        fast = fast.next

    # Hai con trỏ cùng đi, giữ khoảng cách k, cho tới khi fast ra khỏi nhật ký.
    # Nếu k bằng đúng số lượt thì fast đã là None, slow đứng yên ở head (bẫy 5).
    slow = head
    while fast is not None:
        slow = slow.next
        fast = fast.next
    return slow.value


def replay_message(head, k):
    """Trả về thông báo cho nút "Nghe lại" (xem đề, mục 2.2).

    Dùng giải pháp 2 (hai con trỏ, một lượt duyệt) — lý do xem PHAN_TICH.md, mục 4.
    Thứ tự kiểm tra: nhật ký trống được báo trước, kể cả khi k không hợp lệ.
    """
    if head is None:
        return "Nhật ký nghe đang trống."
    if k < 1:
        return "Số lượt phải từ 1 trở lên."

    song = kth_from_end_v2(head, k)
    if song is None:
        return f"Không có bài cách đây {k} lượt nghe."
    return f"Bài cách đây {k} lượt nghe: {song}"


if __name__ == "__main__":
    log = build_log([
        "ZM001 - Bình minh trên phố",
        "ZM002 - Mưa đêm",
        "ZM003 - Đường về nhà",
        "ZM002 - Mưa đêm",
        "ZM004 - Phố cũ",
    ])
    for k in [1, 2, 5, 6, 0]:
        print(replay_message(log, k))
    print(replay_message(None, 1))
    print("Giải pháp 1:", kth_from_end_v1(log, 3), "| Giải pháp 2:", kth_from_end_v2(log, 3))
