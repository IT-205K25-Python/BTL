from book import Book
from student import Student

class Library:
    """Lớp Library quản lý sách và sinh viên."""

    def __init__(self):
        self.books = []       # danh sách đối tượng Book
        self.students = []    # danh sách đối tượng Student

    # ==================== QUẢN LÝ SÁCH ====================

    def add_book(self, book_id, title, author, quantity):
        """Thêm sách mới vào thư viện."""
        # Kiểm tra trùng mã sách
        if self.find_book(book_id) is not None:
            raise ValueError(f"Mã sách '{book_id}' đã tồn tại!")
        book = Book(book_id, title, author, quantity)
        self.books.append(book)
        return book

    def find_book(self, book_id):
        """Tìm sách theo mã, trả về Book hoặc None."""
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def view_books(self):
        """Trả về danh sách hiển thị tất cả sách."""
        if not self.books:
            return "Chưa có sách nào trong thư viện."
        result = []
        for book in self.books:
            result.append(book.show_info())
        return "\n".join(result)

    def search_book(self, book_id):
        """Tìm kiếm sách theo mã, trả về thông tin hoặc lỗi."""
        book = self.find_book(book_id)
        if book is None:
            raise ValueError(f"Không tìm thấy sách có mã '{book_id}'!")
        return book.show_info()

    def delete_book(self, book_id):
        """Xóa sách theo mã."""
        book = self.find_book(book_id)
        if book is None:
            raise ValueError(f"Không tìm thấy sách có mã '{book_id}'!")
        self.books.remove(book)

    # ==================== QUẢN LÝ SINH VIÊN ====================

    def add_student(self, student_id, name, class_name):
        """Thêm sinh viên mới."""
        if self.find_student(student_id) is not None:
            raise ValueError(f"Mã sinh viên '{student_id}' đã tồn tại!")
        student = Student(student_id, name, class_name)
        self.students.append(student)
        return student

    def find_student(self, student_id):
        """Tìm sinh viên theo mã, trả về Student hoặc None."""
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def view_students(self):
        """Trả về danh sách hiển thị tất cả sinh viên."""
        if not self.students:
            return "Chưa có sinh viên nào."
        result = []
        for student in self.students:
            result.append(student.show_info())
        return "\n".join(result)

    def search_student(self, student_id):
        """Tìm kiếm sinh viên theo mã."""
        student = self.find_student(student_id)
        if student is None:
            raise ValueError(f"Không tìm thấy sinh viên có mã '{student_id}'!")
        return student.show_info()

    def delete_student(self, student_id):
        """Xóa sinh viên theo mã."""
        student = self.find_student(student_id)
        if student is None:
            raise ValueError(f"Không tìm thấy sinh viên có mã '{student_id}'!")
        self.students.remove(student)

    # ==================== MƯỢN / TRẢ SÁCH ====================

    def borrow_book(self, student_id, book_id):
        """Sinh viên mượn sách: quantity -= 1."""
        student = self.find_student(student_id)
        if student is None:
            raise ValueError(f"Không tìm thấy sinh viên có mã '{student_id}'!")

        book = self.find_book(book_id)
        if book is None:
            raise ValueError(f"Không tìm thấy sách có mã '{book_id}'!")

        if book.get_quantity() <= 0:
            raise ValueError(f"Sách '{book.title}' đã hết, không thể mượn!")

        book.decrease_quantity()
        return (f"Sinh viên {student.name} đã mượn sách '{book.title}' thành công.\n"
                f"Số lượng còn lại: {book.get_quantity()}")

    def return_book(self, student_id, book_id):
        """Sinh viên trả sách: quantity += 1."""
        student = self.find_student(student_id)
        if student is None:
            raise ValueError(f"Không tìm thấy sinh viên có mã '{student_id}'!")

        book = self.find_book(book_id)
        if book is None:
            raise ValueError(f"Không tìm thấy sách có mã '{book_id}'!")

        book.increase_quantity()
        return (f"Sinh viên {student.name} đã trả sách '{book.title}' thành công.\n"
                f"Số lượng hiện tại: {book.get_quantity()}")
