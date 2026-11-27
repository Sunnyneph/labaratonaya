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
