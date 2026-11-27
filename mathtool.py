import math
import sys


MAX_VALUE=10000      


HELP = """mathtool — решение уравнений вида A*x^2 + B*x + C = 0


Использование:
    python mathtool.py                         вывод справки
    python mathtool.py --help                  вывод справки
    python mathtool.py solve                   ввод коэффициентов с клавиатуры
    python mathtool.py solve -a 1 -b -3 -c 2   решение с заданными коэффициентами

Коэффициенты A, B, C — целые числа, по модулю не превышающие 10000."""


#Разбор параметров командной строки

args = sys.argv[1:]

if len(args) == 0 or args[0] == "--help":
    print(HELP)
    sys.exit(0)

if args[0] != "solve":
    print("ОШИБКА: неизвестная команда", file=sys.stderr)
    sys.exit(1)

#Получение и преобразование данных в целые числа
try:
    if len(args) == 1:
        a = int(input("Введите A: "))
        b = int(input("Введите B: "))
        c = int(input("Введите C: "))
    elif len(args) == 7 and args[1] == "-a" and args[3] == "-b" and args[5] == "-c":
        a = int(args[2])
        b = int(args[4])
        c = int(args[6])
    else:
        print("ОШИБКА: неверный набор параметров или неизвестный параметр", file=sys.stderr)
        sys.exit(1)
except ValueError:
    print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
    sys.exit(1)

