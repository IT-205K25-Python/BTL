class Book:
    """Lớp Book - thể hiện tính Encapsulation (đóng gói)."""

    def __init__(self, book_id, title, author, quantity):
        self.id = book_id
        self.title = title
        self.author = author
        # Encapsulation: __quantity là thuộc tính private, không truy cập trực tiếp
        self.__quantity = 0
        self.set_quantity(quantity)  # dùng setter để validate

    # --- Getter / Setter cho __quantity ---
    def get_quantity(self):
        """Lấy số lượng sách (read-only từ bên ngoài)."""
        return self.__quantity

    def set_quantity(self, value):
        """Gán số lượng - có kiểm tra không được âm."""
        if value < 0:
            raise ValueError("Số lượng sách không được âm!")
        self.__quantity = value

    def decrease_quantity(self, amount=1):
        """Giảm số lượng khi mượn sách."""
        if self.__quantity - amount < 0:
            raise ValueError("Số lượng sách không đủ để mượn!")
        self.__quantity -= amount

    def increase_quantity(self, amount=1):
        """Tăng số lượng khi trả sách."""
        self.__quantity += amount

    # --- Polymorphism: show_info() ---
    def show_info(self):
        """Hiển thị thông tin sách (thể hiện tính Polymorphism)."""
        return f"{self.id} | {self.title} | {self.author} | {self.__quantity}"

    def __str__(self):
        return self.show_info()
