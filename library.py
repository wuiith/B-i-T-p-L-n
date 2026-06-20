from book import Book
from student import Student

class Library:

    def __init__(self):
        self.book_list = []
        self.student_list = []

    def add_book(self):

        code = input("Nhap ma sach: ")
        name = input("Nhap ten sach: ")
        author = input("Nhap tac gia: ")

        while True:

            try:
                quantity = int(input("Nhap so luong: "))

                if quantity < 0:
                    print("So luong khong hop le")
                else:
                    break

            except:
                print("Nhap lai")

        check = False

        for item in self.book_list:
            if item.id == code:
                check = True

        if check:
            print("Ma sach da ton tai")

        else:
            book = Book(code, name, author, quantity)
            self.book_list.append(book)
            print("Them thanh cong")

    def view_book(self):

        if len(self.book_list) == 0:
            print("Khong co sach")

        else:
            for item in self.book_list:
                item.show_info()

    def search_book(self):

        code = input("Nhap ma sach: ")

        found = False

        for item in self.book_list:

            if item.id == code:
                item.show_info()
                found = True

        if found == False:
            print("Book not found")

    def delete_book(self):

        code = input("Nhap ma sach: ")

        found = False

        for item in self.book_list:

            if item.id == code:
                self.book_list.remove(item)
                found = True
                print("Da xoa")

        if found == False:
            print("Book not found")
        def add_student(self):
    
        code = input("Nhap ma sinh vien: ")
        name = input("Nhap ho ten: ")
        classroom = input("Nhap lop: ")

        check = False

        for item in self.student_list:
            if item.id == code:
                check = True

        if check:
            print("Ma sinh vien da ton tai")

        else:
            student = Student(code, name, classroom)
            self.student_list.append(student)
            print("Them thanh cong")

    def view_student(self):

        if len(self.student_list) == 0:
            print("Khong co sinh vien")

        else:
            for item in self.student_list:
                item.show_info()

    def search_student(self):

        code = input("Nhap ma sinh vien: ")

        found = False

        for item in self.student_list:

            if item.id == code:
                item.show_info()
                found = True

        if found == False:
            print("Khong tim thay")

    def delete_student(self):

        code = input("Nhap ma sinh vien: ")

        found = False

        for item in self.student_list:

            if item.id == code:
                self.student_list.remove(item)
                found = True
                print("Da xoa")

        if found == False:
            print("Khong tim thay")