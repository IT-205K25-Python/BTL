from abc import ABC, abstractmethod


class Person(ABC):
    """Lớp trừu tượng Person - thể hiện tính Abstraction."""

    def __init__(self, person_id, name):
        self.id = person_id
        self.name = name

    @abstractmethod
    def show_info(self):
        """Phương thức trừu tượng."""
        pass


class Student(Person):
    """Lớp Student kế thừa Person - thể hiện tính Inheritance."""

    def __init__(self, student_id, name, class_name):
        super().__init__(student_id, name)
        self.class_name = class_name

    # --- Polymorphism: ghi đè show_info() ---
    def show_info(self):
        """Hiển thị thông tin sinh viên (thể hiện tính Polymorphism)."""
        return f"{self.id} | {self.name} | {self.class_name}"

    def __str__(self):
        return self.show_info()
