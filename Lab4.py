#вариант 31
import pymysql
import mysql.connector
from mysql.connector import Error, IntegrityError

class Student:
    __surname__ = None
    __lastname__ = None
    __fathername__ = None
    __groupe__ = None
    __avgball__ = None

    def __init__(self, data_tuple):
        self.__surname__ = data_tuple[0]
        self.__lastname__ = data_tuple[1]
        if data_tuple[2] != "":
            self.__fathername__ = data_tuple[2]
        self.__groupe__ = data_tuple[3]
        self.__avgball__ = float(data_tuple[4])

    def desinit(self):
        result = (self.__surname__, self.__lastname__, self.__fathername__, self.__groupe__, self.__avgball__)
        return result

    @staticmethod
    def read(string):
        list = string.strip().split(';')
        new_tuple = tuple(list)
        return new_tuple

    def __tostring__(self):
        s = f"Студент: {self.__surname__} {self.__lastname__} {self.__fathername__}\nГруппа: {self.__groupe__}\nСредний балл: {self.__avgball__}"
        return s

    def __tocsv__(self):
        s_list = []
        s_list.append(str(self.__surname__))
        s_list.append(str(self.__lastname__))
        s_list.append(str(self.__fathername__))
        s_list.append(str(self.__groupe__))
        s_list.append(str(self.__avgball__))
        csv_s = ';'.join(s_list)
        csv_s += "\n"
        return csv_s

    def print(self):
        print(self.__tostring__())
        print()

    @staticmethod
    def append():
        student = []
        student.append(input("Введите фамилию студента: "))
        student.append(input("Введите имя студента: "))
        student.append(input("Введите отчество студента или пустую строку: "))
        student.append(input("Введите номер группы студента: "))
        student.append(input("Введите средний балл. Отделяйте вещественную часть с помощью точки!! "))
        student = tuple(student)
        new_student = Student(student)
        return new_student

    @staticmethod
    def find():
        student = []
        student.append(input("Введите фамилию студента: "))
        student.append(input("Введите имя студента: "))
        fathername = input("Введите отчество студента или пустую строку: ")
        student.append(fathername)
        student.append(fathername)
        student = tuple(student)
        return student

    def write(self):
        f = open("C:\\Users\\ilyac\\OneDrive\\Документы\\DataSciense\\Длязаписи.txt", 'at', encoding='utf-8')
        csv_str = self.__tocsv__()
        f.write(csv_str)



stud_db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "03032005Il^"
)

my_cursor = stud_db.cursor()
my_cursor.execute("USE `STUDENTS`;")
stud_db.commit()

ins = """INSERT INTO `Student` (`surname`, `name`, 
                    `fathername`, `groupe`, `points`) VALUES
                    (%s, %s, %s, %s, %s)"""

selall = """SELECT `surname`, `name`, `fathername`, `groupe`, `points`
         FROM `Student`;"""

sel = """SELECT `surname`, `name`, `fathername`, `groupe`, `points`
         FROM `Student` WHERE `surname` = %s AND `name` = %s AND 
         (`fathername` = %s OR (%s IS NULL AND `fathername` IS NULL))"""

delete = """DELETE FROM `Student` WHERE `surname` = %s AND `name` = %s AND 
         (`fathername` = %s OR (%s IS NULL AND `fathername` IS NULL))"""

average = """SELECT `groupe`, AVG(`points`) FROM `Student` 
             GROUP BY `groupe` ORDER BY 2;"""

while True:
    print("Выберите пункт, который вы хотите выполнить")
    print("1. Загрузка данных в БД из файла формата csv")
    print("2. Сохранение базы в файл формата csv")
    print("3. Вывод содержимого базы на экран")
    print("4. Добавление новой записи в базу")
    print("5. Поиск и вывод на экран записи по ФИО")
    print("6. Удаление записи по ФИО")
    print("7. Посчитать средний балл по каждой группе")
    print("8. Завершить работу")
    cmd = int(input())
    if (cmd == 1):
        f = open("C:\\Users\\ilyac\\OneDrive\\Документы\\DataSciense\\Базаданных.txt", 'rt', encoding='utf-8')
        data = []
        for string in f:
            new_student = Student.read(string)
            data.append(new_student)
        try:
            my_cursor.executemany(ins, data)
            print("База успешно загружена")
        except IntegrityError as e:
            print("Ошибка целостности данных")
        stud_db.commit()
        print("База успешно загружена")
    elif (cmd == 2):
        my_cursor.execute(selall)
        all_students = my_cursor.fetchall()
        for student in all_students:
            new_student = Student(student)
            new_student.write()
        print("База данных успешно записана в новый файл")
    elif (cmd == 3):
        my_cursor.execute(selall)
        all_students = my_cursor.fetchall()
        for student in all_students:
            new_student = Student(student)
            new_student.print()
    elif (cmd == 4):
        new_student = Student.append()
        tuple_student = new_student.desinit()
        try:
            my_cursor.execute(ins, tuple_student)
            print("Запись успешно добавлена")
        except IntegrityError as e:
            print("Ошибка целостности данных")
        stud_db.commit()
    elif (cmd == 5):
        new_student = Student.find()
        my_cursor.execute(sel, new_student)
        found_student = my_cursor.fetchall()
        found_student = tuple(found_student[0])
        if found_student:
                student = Student(found_student)
                student.print()
        else:
            print("Студент не найден")
    elif (cmd == 6):
        new_student = Student.find()
        my_cursor.execute(sel, new_student)
        found_student = my_cursor.fetchall()
        found_student = tuple(found_student[0])
        if found_student:
            my_cursor.execute(delete, new_student)
            print("Студент успешно удалён")
        else:
            print("Студент не найден")
        stud_db.commit()
    elif (cmd == 7):
        my_cursor.execute(average)
        groupes = my_cursor.fetchall()
        for groupe, avg_points in groupes:
            print(f"Группа: {groupe}\nСредний балл: {avg_points}\n")
    elif (cmd == 8):
        break
    else:
        print("Вы ввели некорректный номер")
