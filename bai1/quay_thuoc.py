"""Nghiệp vụ quầy thuốc Long Châu: danh sách thuốc trên quầy lưu bằng mảng động tự cài.

Mỗi phần tử là một list [mã thuốc, tên thuốc, số hộp]. Lớp DrugArray dùng _data = [None] * capacity như vùng lưu trữ
có số ô cố định: chỉ đọc, gán theo chỉ số; đầy thì tạo vùng gấp đôi và chép sang (đếm vào copies).
"""


class DrugArray:
    """Mảng động chứa thuốc trên quầy: capacity ban đầu 1, gấp đôi khi đầy, không thu gọn."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0                          # số phần tử đã chép khi đổi vùng lưu trữ
        self.checks = 0                          # số lần so sánh mã khi tìm

    def size(self):
        """Có sẵn. Số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Có sẵn. Số ô của vùng lưu trữ hiện tại."""
        return self._capacity

    def get(self, i):
        """Có sẵn. Phần tử tại chỉ số i (0 đến size() - 1); sai báo IndexError."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self, new_capacity):
        """Hàm phụ: tạo vùng mới gấp đôi, chép toàn bộ phần tử, đếm copies."""
        new_data = [None] * new_capacity
        for j in range(self._size):
            new_data[j] = self._data[j]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Thêm item vào cuối; đầy thì gấp đôi số ô. Không dùng list.append trên _data."""
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Chỉ số đầu tiên của thuốc có mã code (không phân biệt hoa thường) hoặc None; mỗi lần so sánh mã tăng checks 1."""
        key = code.strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == key:
                return i
        return None

    def items(self):
        """List các thuốc theo thứ tự (chỉ lấy size phần tử đầu, không lấy ô trống)."""
        return [self._data[j] for j in range(self._size)]


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    """Có sẵn. DrugArray chứa 3 thuốc mẫu (đã đặt lại copies, checks về 0)."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def receive(shelf, code, name, qty_text):
    """Nhập thuốc: mã đã có thì cộng số hộp (bỏ qua tên), mã mới thì thêm vào cuối.
    Trả về ("cộng", thuốc) hoặc ("thêm", thuốc).
    Lỗi (quầy giữ nguyên): thông báo đúng docstring."""
    code = code.strip()
    name = name.strip() if name is not None else ""
    # Kiểm tra mã: LC + 3 chữ số
    if len(code) != 5 or code[:2].upper() != "LC" or not code[2:].isdigit():
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    # Kiểm tra số hộp
    try:
        qty = int(qty_text)
    except (TypeError, ValueError):
        raise ValueError("Số hộp phải là số nguyên dương")
    if qty <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    # Tìm mã (không phân biệt hoa thường)
    idx = shelf.find(code)
    if idx is not None:
        # Cộng dồn
        drug = shelf.get(idx)
        drug[2] += qty
        return ("cộng", drug)
    # Mã mới: tên không được trống
    if not name:
        raise ValueError("Tên thuốc không được để trống")
    # Chuẩn hóa mã viết hoa
    new_code = code.upper()
    drug = [new_code, name, qty]
    shelf.append(drug)
    return ("thêm", drug)


def sell(shelf, code, qty_text):
    """Bán thuốc, trả về thuốc sau khi bán.
    Lỗi (quầy giữ nguyên): thông báo đúng docstring."""
    code = code.strip()
    # Kiểm tra số hộp trước
    try:
        qty = int(qty_text)
    except (TypeError, ValueError):
        raise ValueError("Số hộp phải là số nguyên dương")
    if qty <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    idx = shelf.find(code)
    if idx is None:
        raise ValueError("Không có thuốc " + code.strip().upper())
    drug = shelf.get(idx)
    if drug[2] < qty:
        raise ValueError("Không đủ hàng: còn " + str(drug[2]) + " hộp")
    drug[2] -= qty
    return drug
