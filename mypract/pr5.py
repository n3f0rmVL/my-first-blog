'''
    Абстрактные классы и методы
'''
#инструменты для создания абстрактных классов определены в модуле abc, который надо подключать
import abc
#ключевые компоненты: класс ABC и аннотация @abstractmethod
#абстрактные классы определяются как обычные класс, но наследуются от класса ABC из модуля abc
import abc
class Shape(abc.ABC):
    pass
#абстрактные классы объявляют некоторый общий функционал
#для классов наследников, некоторые функционал может не иметь никакой реализации
#подобный функционал офомрляется в классе в виоде абстратк. методов
#класс геомет. фигуры может иметь методы вычисл. периметра, площади
#нельзя определить общую формулу для вычисления площади всех фигур, для каждой может отличатся
import abc
class Shape(abc.ABC):
    @abc.abstractmethod
    def area (self): pass
#метод area() абстрактен здесь, т.к. не нужен конкретный функционал вызываем pass
#напрямую нельзя создать объект абстракт. класса с абстракт. методами, используя его констр.
'''import abc
class Shape(abc.ABC):
    @abc.abstractmethod
    def area (self): pass
shape = Shape()
print(shape)'''
#классы наследники должны реализ. все абстракт. методы абстракт. класса
#сейчас будет прямоугольник
import abc
class Shape(abc.ABC):
    @abc.abstractmethod
    def area (self): pass
#класс прямоугольника
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area (self): return self.width * self.height
rect = Rectangle(30, 50)
print("Rectangle area:", rect.area())
#подобным образом определяются и други типы фигур
#как круг
import abc
class Shape(abc.ABC):
    @abc.abstractmethod
    def area (self): pass #площадь
#класс прямоугольника
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area (self): return self.width * self.height
#класс круга
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area (self): return self.radius * self.radius * 3.14
def print_area(shape):
    print("Area:", shape.area())
rect = Rectangle(30, 50)
circle = Circle(30)
print_area(rect)
print_area(circle)
#тут для вывода площади определена print_area
#которая принимает любую фигуру
#абстрактные классы также могут определять атрибуты, неабстракт. методы
import abc
class Shape(abc.ABC):
    def __init__(self, x, y):
        self.x = x
        self.y = y
    @abc.abstractmethod
    def area (self): pass #абс. метод
    def print_point(self): #неабс. метод
        print("X:", self.x, "\tY:", self.y)
#прямоугольник
class Rectangle(Shape):
    def __init__(self, x, y, width, height):
        super().__init__(x, y)
        self.width = width
        self.height = height
    def area (self): return self.width * self.height
rect = Rectangle(10, 20, 100, 100)
rect.print_point()
'''
    Обработка ошибок и исключение
Конструкция try.except.finally
'''
#try..except имеет след. формальное опред.
'''
try:
    инструкции
except [Тип_исключения]:
    инструкции
'''
try:
    number = int(input("Введите число "))
    print("Введённое число:", number)
except:
    print("Преобразование прошло неудачно")
print("Завершение программы")
'''
Блок finally
'''
try:
    number = int(input("Введите число: "))
    print("Введённое число:", number)
except:
    print("Преобразование прошло неудачно")
finally:
    print("Блок try завершил выполнение")
print("Завершение программы")
#этот блок выполняется вне зависимости от исключения или нет
#но он не обрабатыват исключения, без блока except ошибка просто аварийно завершит приложение
'''try:
    number = 3/0
    print(number)
finally:
    print("Блок try завершил выполнение")
print("Завершение программы")'''
'''
    except и обработка разных типов исключений
Встроенные типы исключений
'''
#можно конкретизировать тип обрабат. исключения
try:
    number = int(input("Введите число: "))
    print("Введённое число:", number)
except ValueError:
    print("Преобразование прошло неудачно")
print("Завершение программы")
'''
BaseException: базовый тип для всех встроенных исключений
Exception: базовый тип, обычно для создания своих типов искл.
ArithmeticError: базовый тип, связ. с арифм. операциями (OverflowError, ZeroDivisionError, FloatingPointError)
BufferError: при невозможности выполнить операцию с буфером
LookupError: базовый тип, при обращении в коллекциях по некоррект. ключу или индексу IndexError, KeyError)
'''
'''
Получение информации об исключении
'''
try:
    number = int(input("Введите число: "))
    print("Введённое число:", number)
except ValueError as e:
    print("Сведения об исключении", e)
print("Завершение программы")
'''
    Генерация исключений и создание своих типов исключений
Генерация исключений и оператор raise
'''
try:
    age = int(input("Введите возраст: "))
    if age > 110 or age < 1:
        raise Exception("Некорректный возраст")
    print("Ваш возраст:", age)
except ValueError:
    print("Введены некорректные данные")
except Exception as e:
    print(e)
print("Завершение программы")
#Оператору raise передаётся объект BaseException
'''
Создание своих типов исключений
'''
class PersonAgeException(Exception):
    def __init__(self, age, minage, maxage):
        self.age = age
        self.minage = minage
        self.maxage = maxage
    def __str__(self):
        return f"Недопустимое значение: {self.age}. " \
        f"Возраст долженр быть в диапазоне от {self.minage} до {self.maxage}"
class Person:
    def __init__(self, name, age):
        self.__name = name #устан. имя
        minage, maxage = 1, 110
        if minage < age < maxage: #устан. возраст
            self.__age = age
        else:
            raise PersonAgeException(age, minage, maxage)
    def display_info(self):
        print(f"Имя: {self.__name} Возраст: {self.__age}")
try:
    tom = Person("Tom", 37)
    tom.display_info()
    bob = Person("Bob", -23)
    bob.display_info()
except PersonAgeException as e:
    print(e)
