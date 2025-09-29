'''
    Инкапсуляция, атрибуты и свойства
'''
#Инкапсуляция скрывает функционал и предотвращает прямой доступ из вне
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    def print_person(self):
        print(f"Имя: {self.__name}\tВозраст: {self.__age}")
tom = Person("Tom", 39)
tom.__name = "Человек-Паук"
tom.__age = -129
tom.print_person()
#Атрибут с началом из __ python пределяет по шаблону _ClassName__atribute
#Но можно использовать полное имя атрибута
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    def print_person(self):
        print(f"Имя {self.__name}\tВозраст: {self.__age}")
tom = Person("Tom", 39)
tom._Person__name = "Человек-Паук"
tom.print_person()
#Но без названия атрибутов нельзя изменить
'''
Методы доступа. Геттеры и сеттеры
'''
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    #сеттер для возраста
    def set_age(self, age):
        if 0 < age < 110:
            self.__age = age
        else:
            print("Недопустимый возраст")
    #геттер для возраста
    def get_age(self):
        return self.__age
    #геттер для имени
    def get_name(self):
        return self.__name

    def print_person(self):
        print(f"Имя: {self.__name}\tВозраст: {self.__age}")
tom = Person("Tom", 39)
tom.print_person()
tom.set_age(-3486)
tom.set_age(25)
tom.print_person()
'''
Аннотации свойств
'''
#Аннтоации предваряются символом @
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    #свойство-геттер
    @property
    def age(self):
        return self.__age
    #свойство-сеттер
    @age.setter
    def age(self, age):
        if 0 < age < 110:
            self.__age = age
        else:
            print("Недопустимый возраст")
    @property
    def name(self):
        return self.__name
    def print_person(self):
        print(f"Имя: {self.__name}\tВозраст: {self.__age}")
tom = Person("Tom", 39)
tom.print_person()
tom.age = -3486
print(tom.age)
tom.age = 25
tom.print_person()
'''
    Наследование
class подкласс (суперкласс):
    методы_подкласса
'''
#позволяет создавать класс на основе готового
#подкласс и суперкласс - ключ. понятия
#подкласс наслед. от суперкласса все публичные атрибуты и методы
#суперкласс ещё базовый/родительский
#а подкласс производный/дочерний
class Person:
    def __init__(self, name):
        self.__name = name
    @property
    def name(self):
        return self.__name
    def display_info(self):
        print(f"Name: {self.__name} ")
class Employee(Person):
    def work(self):
        print(f"{self.name} works")
tom = Employee("Tom")
print(tom.name)
tom.display_info()
tom.work()
'''
Множественное наследование
'''
class Employee:
    def work(self):
        print("Employee works")
class Student:
    def study(self):
        print("Student studies")
class WorkingStudent(Employee, Student):
    pass
tom = WorkingStudent()
tom.work()
tom.study()
#наследуемые классы могут быть сложнее
class Employee:
    def __init__(self, name):
        self.__name = name
    @property
    def name(self):
        return self.__name
    def work(self):
        print(f"{self.name} works")
class Student:
    def __init__(self, name):
        self.__name = name
    @property
    def name(self):
        return self.__name
    def study(self):
        print(f"{self.name} studies")
class WorkingStudent(Employee, Student):
    pass
tom = WorkingStudent("Tom")
tom.work()
tom.study()
#имена в методах/атрибутах не долж. повтор.
'''
    Переопределение функционала базового класса
'''
class Person:
    def __init__(self, name):
        self.__name = name
    @property
    def name(self):
        return self.__name
    def display_info(self):
        print(f"Name: {self.__name} ")
class Employee(Person):
    def work(self):
        print(f"{self.name} works")
#Но что, если мы хотим что-то изменить?
#Добавить новый атрибут, который хранит
#компанию работы, или изм. реализацию
class Person:
    def __init__(self, name):
        self.__name = name
    @property
    def name(self):
        return self.__name
    def display_info(self):
        print(f"Name: {self.__name}")
class Employee(Person):
    def __init__(self, name, company):
        super().__init__(name)
        self.company = company
    def display_info(self):
        super().display_info()
        print(f"Company: {self.company}")
    def work(self):
        print(f"{self.name} works")
tom = Employee("Tom", "Microsoft")
tom.display_info()
#super() это обращение к базовому классу
'''
Проверка типа объекта
isinstance(object, type)
'''
class Person:
    def __init__(self, name):
        self.__name = name
    @property
    def name(self):
        return self.__name
    def do_nothing(self):
        print(f"{self. name} does nothing")
#класс работника
class Employee(Person):
    def work(self):
        print(f"{self.name} works")
#класс студента
class Student(Person):
    def study(self):
        print(f"{self.name} studies")
def act(person):
    if isinstance(person, Student):
        person.study()
    elif isinstance(person, Employee):
        person.work()
    elif isinstance(person, Person):
        person.do_nothing()
tom = Employee("Tom")
bob = Student("Bob")
sam = Person("Sam")
act(tom)
act(bob)
act(sam)
'''
    Атрибуты классов и статические методы
'''
class Person:
    type = "Person"
    description = "Describes a person"
print(Person.type)
print(Person.description)
Person.type = "Class Person"
print(Person.type)
#здесь в классе Person два атрибута
#type с именем класса, и description с описанием класса
#для обращения к атрибутам можно использовать имя класса, например Person.type
#подобные атрибуты общие для всех объектов класса
class Person:
    type = "Person"
    def __init__(self, name):
        self.name = name
tom = Person("Tom")
bob = Person("Bob")
print(tom.type)
print(bob.type)
#изменим атрибут класса
Person.type = "Class Person"
print(tom.type)
print(bob.type)
#атрибуты класса могут применятся когда надо определить некоторые общие данные для всех объектов
class Person:
    default_name = "Undefined"
    def __init__(self, name):
        if name:
            self.name = name
        else:
            self.name = Person.default_name
tom = Person("Tom")
bob = Person("")
print(tom.name)
print(bob.name)
'''
Атрибут класса
'''
class Person:
    name = "Undefined"
    def print_name(self):
        print(self.name)
tom = Person()
bob = Person()
tom.print_name()
bob.print_name()

bob.name = "Bob"
bob.print_name()
tom.print_name()
'''
Статические методы
@staticmethod
'''
class Person:
    __type = "Person"
    @staticmethod
    def print_type():
        print(Person.__type)
Person.print_type()

tom = Person()
tom.print_type()
'''
    Класс object. Строковое представление объекта
'''
#с 3-й версии языка все классы неявно имеют общий суперкласс object, и все классы по умолчанию наследуют его методы
#наиболее используемый метод __str__()
'''class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"Name: {self.name} Age: {self.age}")
tom = Person("Tom", 23)
print(tom)'''
#чтобы не было ошибки нужен display_info
#или __str__()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info(self):
        print(self)
        #print(self.__str__()) или так
    def __str__(self):
        return f"Name: {self.name} Age: {self.age}"
tom = Person("Tom", 23)
print(tom)
tom.display_info()
'''
    Перегрузка операторов
'''
#в модуле operator определён ряд функций
#чтобы определить оператор, класс должен реализовать соответств. функцию
#так, для сложения надо __add__()
#поэтому внутри класса надо эту функцию
class Counter:
    def __init__(self, value):
        self.value = value
        #переопределение оп. сложения
    def __add__(self, other):
        return Counter(self.value + other.value)
counter1 = Counter(5)
counter2 = Counter(15)
counter3 = counter1 + counter2
print(counter3.value)
#или
class Counter:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return Counter(self.value + other)
counter1 = Counter(5)
counter3 = counter1 + 6
print(counter3.value)
#теперь второй параметр = обычное число
#возвращаемый тип ряда операторов не определён
#можно вернуть обычное число
class Counter:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return self.value + other
counter1 = Counter(5)
result = counter1 + 7
print(result)
'''
Истинность объекта
'''
class Counter:
    def __init__(self, value):
        self.value = value
    def __bool__(self):
        return self.value > 0
def test(counter):
    if counter: print("Counter = True")
    else: print("Counter = False")
counter1 = Counter(3)
test(counter1)
counter2 = Counter(-3)
test(counter2)
#или можно использовать объект Counter в цикле while
#в качестве условия:
class Counter:
    def __init__(self, value):
        self.value = value
    def __bool__(self):
        return self.value > 0
counter1 = Counter(3)
while(counter1):
    print("Counter1: ", counter1.value)
    counter1.value -=1
'''
Операторы, которые возвращают значение bool
'''
class Counter:
    def __init__(self, value):
        self.value = value
    def __gt__(self, other):
        return self.value > other.value
    def __lt__(self, other):
        return self.value < other.value
counter1 = Counter(1)
counter2 = Counter(2)
if counter1 > counter2:
    print("counter1 больше чем counter2")
elif counter1 < counter2:
    print("counter1 меньше чем counter2")
else:
    print("counter1 и counter2 равны")
'''
Операции обращения по индексу
obj[index]
'''
#обычно применены по отн. к колекциям
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    def __getitem__(self, prop):
        if prop == "name": return self.__name
        elif prop == "age": return self.__age
        return None
tom = Person("Tom", 39)
print("Name:", tom["name"])
print("Age:", tom["age"])
print("Id:", tom["id"])
'''
Проверка наличия свойства
значение in последовательность
'''
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __contains__(self, prop):
        if prop == "name" or prop == "age": return True
        return False
tom = Person("Tom", 39)
print("name" in tom)
print("id" in tom)
#за реализацию in отвечает __contains__()
#первый параметр текущий объект
#второй проверяемое значение слева от in
'''
Реализация операторов парами
'''
class Counter:
    def __init__(self, value):
        self.value = value
    def __eq__(self, other): return self.value == other.value
    def __ne__(self, other): return not (self == other)

    def __gt__(self, other): return self.value > other.value
    def __le__(self, other): return not (self > other)

    def __lt__(self, other): return self.value < other.value
    def __ge__(self, other): return not (self < other)
c1 = Counter(1)
c2 = Counter(2)
print(c1 == c2)
print(c1 != c2)
print(c1 < c2)
print(c1 >= c2)
