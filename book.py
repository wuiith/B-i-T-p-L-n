from abc import ABC, abstractmethod

class LibraryItem(ABC):

    @abstractmethod
    def show_info(self):
        pass


class Book(LibraryItem):

    def __init__(self, code, name, author, quantity):
        self.id = code
        self.title = name
        self.author = author
        self.__quantity = quantity

    def get_quantity(self):
        return self.__quantity

    def borrow(self):
        if self.__quantity > 0:
            self.__quantity -= 1
            return True
        return False

    def give_back(self):
        self.__quantity += 1

    def show_info(self):
        print(self.id, "-", self.title, "-", self.author, "-", self.__quantity)