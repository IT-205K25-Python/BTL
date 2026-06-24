import sys
import io

# Fix lỗi hiển thị tiếng Việt trên Windows console
try:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
except Exception:
    pass  # fallback nếu không hỗ trợ

from library import Library


def get_int(prompt):
    """Hàm nhập số nguyên an toàn, xử lý ngoại lệ."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")


def get_positive_int(prompt):
    """Hàm nhập số nguyên dương an toàn."""
    while True:
        value = get_int(prompt)
        if value < 0:
            print("Lỗi: Giá trị không được âm! Vui lòng nhập lại.")
        else:
            return value


def main():
    library = Library()

    while True:
        print()
        print("=" * 40)
        print("       LIBRARY MANAGEMENT")
        print("=" * 40)
        print("1.  Add Book")
        print("2.  View Books")
        print("3.  Search Book")
        print("4.  Delete Book")
        print("5.  Add Student")
        print("6.  View Students")
        print("7.  Search Student")
        print("8.  Delete Student")
        print("9.  Borrow Book")
        print("10. Return Book")
        print("0.  Exit")
        print("=" * 40)

        choice = input("Your choice: ").strip()

        try:
            # --- Quản lý Sách ---
            if choice == "1":
                print("\n--- ADD BOOK ---")
                book_id = input("Mã sách: ").strip()
                title = input("Tên sách: ").strip()
                author = input("Tác giả: ").strip()
                quantity = get_positive_int("Số lượng: ")
                library.add_book(book_id, title, author, quantity)
                print(">> Đã thêm sách thành công!")

            elif choice == "2":
                print("\n--- BOOK LIST ---")
                print(library.view_books())

            elif choice == "3":
                print("\n--- SEARCH BOOK ---")
                book_id = input("Nhập mã sách cần tìm: ").strip()
                print("Đã tìm thấy sách:")
                print(library.search_book(book_id))

            elif choice == "4":
                print("\n--- DELETE BOOK ---")
                book_id = input("Nhập mã sách cần xóa: ").strip()
                library.delete_book(book_id)
                print(">> Đã xóa sách thành công!")

            # --- Quản lý Sinh viên ---
            elif choice == "5":
                print("\n--- ADD STUDENT ---")
                student_id = input("Mã sinh viên: ").strip()
                name = input("Họ tên: ").strip()
                class_name = input("Lớp: ").strip()
                library.add_student(student_id, name, class_name)
                print(">> Đã thêm sinh viên thành công!")

            elif choice == "6":
                print("\n--- STUDENT LIST ---")
                print(library.view_students())

            elif choice == "7":
                print("\n--- SEARCH STUDENT ---")
                student_id = input("Nhập mã sinh viên cần tìm: ").strip()
                print("Đã tìm thấy sinh viên:")
                print(library.search_student(student_id))

            elif choice == "8":
                print("\n--- DELETE STUDENT ---")
                student_id = input("Nhập mã sinh viên cần xóa: ").strip()
                library.delete_student(student_id)
                print(">> Đã xóa sinh viên thành công!")

            # --- Mượn / Trả sách ---
            elif choice == "9":
                print("\n--- BORROW BOOK ---")
                student_id = input("Nhập mã sinh viên: ").strip()
                book_id = input("Nhập mã sách cần mượn: ").strip()
                print(library.borrow_book(student_id, book_id))

            elif choice == "10":
                print("\n--- RETURN BOOK ---")
                student_id = input("Nhập mã sinh viên: ").strip()
                book_id = input("Nhập mã sách cần trả: ").strip()
                print(library.return_book(student_id, book_id))

            # --- Thoát ---
            elif choice == "0":
                print("\n>> Cảm ơn bạn đã sử dụng chương trình!")
                break

            else:
                print("Lỗi: Lựa chọn không hợp lệ! Vui lòng chọn từ 0-10.")

            input("\nNhấn Enter để tiếp tục...")

        except ValueError as e:
            print(f"Lỗi: {e}")
            input("\nNhấn Enter để tiếp tục...")


if __name__ == "__main__":
    main()
