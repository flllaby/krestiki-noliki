from abc import ABC, abstractmethod
import os

#--bas-cls
class lib:
    def __init__(self):
        self._boksi = []
        self._user = []
        self._bibliotecar = []
        self._current_user = None

#--abstract
class Biblioteca(ABC):
    def __init__(self, name):
        self._name = name  

    @abstractmethod
    def get_role(self):
        pass

    @property
    def name(self):
        return self._name

#--boksi
class boksi:
    def __init__(self, tit, author, status=False):
        self.author = author
        self.tit = tit
        self.status = status

    def info(self):  
        if self.status:          
            status_t = "выдана"
        else:                   
            status_t = "доступна"
        return f"{self.tit} - {self.author} ({status_t})"
    
    def get_info(self):  
        return self.info()

#--cls
class user(Biblioteca):
    def __init__(self, name, zaim_bok=None):
        super().__init__(name)
        self.zaim_bok = zaim_bok if zaim_bok else []

    def get_role(self):
        return "user"

class bibliotecar(Biblioteca):
    def __init__(self, name):
        super().__init__(name)

    def get_role(self):
        return "bibliotecar"

#--lib
class Lib(lib):
    def __init__(self):
        super().__init__()
        self.load_data()

        if not self._bibliotecar:
            self._bibliotecar.append(bibliotecar("библиотекар"))
   
        if not self._boksi:
            self._boksi = [
                boksi("Куст сирени", "А.И.Куприн", False),
                boksi("Гранатовый браслет", "А.И.Куприн", False),
                boksi("Палата №6", "А.П.Чехов", False),
                boksi("Толстый и тонкий", "А.П.Чехов", False),
                boksi("Горе от ума", "Грибоедов", False)
            ]
    
    #--file
    def data(self):
        with open('book.txt', 'w', encoding='utf-8') as f:
            for book in self._boksi:
                status_num = 1 if book.status else 0
                f.write(f"{book.tit}|{book.author}|{status_num}\n")

        with open('users.txt', 'w', encoding='utf-8') as f:
            for usr in self._user:
                books_str = ','.join(usr.zaim_bok)
                f.write(f"{usr.name}|{books_str}\n")

        with open('bibliotecars.txt', 'w', encoding='utf-8') as f:
            for bib in self._bibliotecar:
                f.write(f"{bib.name}\n")
    
    def load_data(self):
        if os.path.exists('book.txt'):
            try:
                with open('book.txt', 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            parts = line.split('|')
                            if len(parts) == 3:
                                tit, author, status = parts
                                book = boksi(tit, author, status == '1')
                                self._boksi.append(book)
            except:
                pass
 
        if os.path.exists('users.txt'):
            try:
                with open('users.txt', 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            parts = line.split('|')
                            if len(parts) >= 1:
                                name = parts[0]
                                borrowed_books = []
                                if len(parts) > 1 and parts[1]:
                                    borrowed_books = parts[1].split(',')
                                usr = user(name, borrowed_books)
                                self._user.append(usr)
            except:
                pass
        
        if os.path.exists('bibliotecars.txt'):
            try:
                with open('bibliotecars.txt', 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            bib = bibliotecar(line)
                            self._bibliotecar.append(bib)
            except:
                pass
    
    #--bibl
    def bibliotecar_add_book(self):
        print("Добавить новую книгу")
        tit = input("Введите название книги: ").strip()
        author = input("Введите автора книги: ").strip()
        
        n_bok = boksi(tit, author, False)
        self._boksi.append(n_bok)
        self.data()
        print(f"Книга '{tit}' добавлена")
    
    def bibliotecar_remove_book(self):
        print("Удалить книгу")
        
        if not self._boksi:
            print("В библиотеке нет книг.")
            return
        
        print("Список книг:")
        for i, book in enumerate(self._boksi, 1):
            print(f"{i}. {book.get_info()}")
        
        try:
            index = int(input("Введите номер книги для удаления: ")) - 1
            if 0 <= index < len(self._boksi):
                removed_book = self._boksi.pop(index)
                print(f"Книга '{removed_book.tit}' удалена")
                

                for usr in self._user:
                    if removed_book.tit in usr.zaim_bok:
                        usr.zaim_bok.remove(removed_book.tit)
                
                self.data()
            else:
                print("Неверный номер")
        except:
            pass
    def bibliotecar_reg(self):
        print("Регистрация")
        name = input("Введите имя пользователя: ").strip()
    
        new_user = user(name)
        self._user.append(new_user)
        self.data()
        print(f" Пользователь '{name}' зарегистрирован")
    
    def bibliotecar_check_user(self):
        print("Все пользователи")
        
        if not self._user:
            print("Нет зарегистрированных пользователей.")
            return
        
        for i, usr in enumerate(self._user, 1):
            print(f"{i}. {usr.name}")
    
    def bibliotecar_check(self):
        print("Все книги в библиотеке")
        
        if not self._boksi:
            print("В библиотеке нет книг.")
            return
        
        for i, book in enumerate(self._boksi, 1):
            print(f"{i}. {book.get_info()}")
    #-user
    def check_bok(self):
        print("Доступные книги")
        available_books = [book for book in self._boksi if not book.status]
        
        if not available_books:
            print("Нет доступных книг.")
            return
        
        for i, book in enumerate(available_books, 1):
            print(f"{i}. {book.get_info()}")
    
        print("Взять книгу")
        
        available_books = [book for book in self._boksi if not book.status]
        if not available_books:
            print("Нет доступных книг.")
            return
        
        for i, book in enumerate(available_books, 1):
            print(f"{i}. {book.get_info()}")
        
        try:
            index = int(input("Введите номер книги: ")) - 1
            if 0 <= index < len(available_books):
                book_to_take = available_books[index]
                
                for book in self._boksi:
                    if book.tit == book_to_take.tit:
                        book.status = True
                        break
                
                self._current_user.zaim_bok.append(book_to_take.tit)
                self.data()
                print(f" Вы взяли книгу: '{book_to_take.tit}'")
            else:
                print("Неверный номер")
        except:
            pass

    def otd_bok(self):
        print("Вернуть книгу")
        
        if not self._current_user.zaim_bok:
            print("У вас нет взятых книг.")
            return
        
        print("Ваши книги:")
        for i, book_title in enumerate(self._current_user.zaim_bok, 1):
            print(f"{i}. {book_title}")
        
        try:
            index = int(input("Введите номер книги для возврата: ")) - 1
            if 0 <= index < len(self._current_user.zaim_bok):
                book_title = self._current_user.zaim_bok.pop(index)
                
                for book in self._boksi:
                    if book.tit == book_title:
                        book.status = False
                        break
                
                self.data()
                print(f"Вы вернули книгу: '{book_title}'")
            else:
                print(" Неверный номер!")
        except:
            pass
        
    def show_zaim_bok(self):
        print("Ваши книги")
        
        if not self._current_user.zaim_bok:
            print("У вас нет взятых книг.")
            return
        
        for i, book_title in enumerate(self._current_user.zaim_bok, 1):
            print(f"{i}. {book_title}")
    
    #--menu
    def menu_bibliotecar(self):
        if self._bibliotecar:
            self._current_user = self._bibliotecar[0]
        
        while True:
            print("Меню библиотекаря")
            print("-----------------")
            print("1.Добавить новую книгу")
            print("2.Удалить книгу из системы")
            print("3.Зарегистрировать нового пользователя")
            print("4.Посмотреть список всех пользователей")
            print("5.Просмотреть список всех книг (с их статусами)")
            print("6.Выйти из библиотеки")
            print("-----------------")
            
            choice = input("Выберите действие: ").strip()
            
            if choice == "1":
                self.bibliotecar_add_book()
            elif choice == "2":
                self.bibliotecar_remove_book()
            elif choice == "3":
                self.bibliotecar_reg()
            elif choice == "4":
                self.bibliotecar_check_user()
            elif choice == "5":
                self.bibliotecar_check()
            elif choice == "6":
                break
            else:
                print("Неверный выбор")
    
    def menu_user(self):
        if not self._user:
            print("Нет зарегистрированных пользователей.")
            name = input("Введите ваше имя: ").strip()
            if name:
                new_user = user(name)
                self._user.append(new_user)
                self._current_user = new_user
                self.data()
            else:
                print("Имя не может быть пустым!")
                return

        print("Выбор пользователя")

        for i, usr in enumerate(self._user, 1):
            print(f"{i}. {usr.name}")
        print(f"{len(self._user) + 1}.  Создать нового пользователя")
        
        try:
            choice = int(input("Выберите пользователя: "))
            if 1 <= choice <= len(self._user):
                self._current_user = self._user[choice - 1]
                print(f"Добро пожаловать, {self._current_user.name}!")
            elif choice == len(self._user) + 1:
                name = input("Введите ваше имя: ").strip()
                new_user = user(name)
                self._user.append(new_user)
                self._current_user = new_user
                self.data()
                print(f"Добро пожаловать, {name}")
            else:
                print("Неверный выбор")
                return
        except:
            pass
            print("Введите число")
            return
        
        while True:
            print("Меню пользователя")
            print("-----------------")
            print("1.Просмотреть доступные книги.")
            print("2.Взять книгу")
            print("3.Вернуть книгу.")
            print("4.Просмотреть список взятых книг.")
            print("5.Выйти из библиотеки")
            print("-----------------")
            
            choice = input("Выберите действие: ").strip()
            
            if choice == "1":
                self.check_bok()
            elif choice == "2":
                self.get_bok()
            elif choice == "3":
                self.otd_bok()
            elif choice == "4":
                self.show_zaim_bok()
            elif choice == "5":
                break
            else:
                print("Неверный выбор")
    
    def vib_polz(self):
        while True:
            print("Библиотека")
            print("1. Библиотекарь")
            print("2. Пользователь")
            print("3. Выход")
            
            choice = input("Выберите учетную запись: ").strip()
            
            if choice == "1":
                self.menu_bibliotecar()
            elif choice == "2":
                self.menu_user()
            elif choice == "3":
                self.data()
                print("До свидания")
                break
            else:
                print("Неверный выбор")


    #--zap
if __name__ == "__main__":
    library = Lib()
    library.vib_polz()


