import math
import os
import time

RED = '\u001b[41m'
YELLOW = '\u001b[43m'
GREEN = '\u001b[42m'
BLUE = '\u001b[44m'
WHITE = '\u001b[47m'
BLACK = '\u001b[40m'
END = '\u001b[0m'


# Рисует флаг Литвы
def flag():
    print("Флаг Литвы")
    for i in range(6):
        if i < 2:
            print(f"{YELLOW}{' ' * 24}{END}")
        elif i < 4:
            print(f"{GREEN}{' ' * 24}{END}")
        else:
            print(f"{RED}{' ' * 24}{END}")


# Рисует одну строку узора
def drawlines(offset, line):
    of = ' ' * offset
    st = ' ' * line
    mid = ' ' * (line * (line - 1))
    for _ in range(2):
        print(f"{WHITE}{of}{BLACK}{st}{WHITE}{mid}{BLACK}{st}{WHITE}{of}{END}", end="")
    print()


# Создает симметричный узор
def pattern():
    print("Узор E")
    for height in range(5):
        offset = 0
        for i in range(6):
            drawlines(offset, 6 - i)
            offset += 6 - i


# Выводит график функции y = |x| в первой четверти
def function():
    print("График y = |x| в первой четверти")
    print(f"{BLACK}^{END}")
    for i in range(8):
        print(f"{BLACK}|{WHITE}{' ' * ((2 * (8 - i)) - 1)}{BLACK}*{END}")
    print(f"{BLACK}*------------------>{END}")
    print()


# Считает среднее по модулю для чисел на чётных и нечётных позициях в файле
def file():
    print("Среднее по модулю чисел на чётных и нечётных позициях в файле sequence.txt")
    file = open('sequence.txt', 'r')
    list1 = []
    for number in file:
        list1.append(float(number))
    len_list = len(list1)
    even = 0
    odd = 0
    for i in range(len_list):
        if i % 2 == 0:
            even += abs(list1[i])
        else:
            odd += abs(list1[i])
    even = round(even / math.ceil(len_list / 2), 1)
    odd = round(odd / (len_list // 2), 1)
    file.close()
    s = ""
    for i in range(11):
        s += str(i)
        if i < 10:
            s += "-" * 9
    print(f"{BLACK}{s}{END}")
    print(f"{RED}{' ' * ((int(10 * even)) - len(str(even)))}{str(even)}{END}")
    print(f"{BLUE}{' ' * ((int(10 * odd)) - len(str(odd)))}{str(odd)}{END}")
    print(f"{RED}чётные позиции{WHITE}     {BLUE}нечётные позиции{END}")



if __name__ == "__main__":
    flag()
    pattern()
    function()
    file()
