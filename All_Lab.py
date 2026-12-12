from laba1 import main as lab1_main
from laba2 import main as lab2_main
from laba3 import main as lab3_main
from laba4 import main as lab4_main
from laba5 import main as lab5_main
from laba6 import main as lab6_main
from laba7 import main as lab7_main

def f_input(*,type: type|None = None,
            string:str = '',
            key = lambda x: True,
            errStr = 'Что-то пошло не так, попробуйте снова.'):    
    if string!='':
        string+=': '
    while True:
        try:
            n = type(input(string)) if type is not None else input(string)
            if key(n):
                return n
            else:
                print(errStr)
        except ValueError:
            print('Неверный формат')

run = True
while run:
    nomer = f_input(type=int,string='Введите номер лабораторной работы (1-7) или 0 для выхода', key=lambda x: 0 <= x <= 7, errStr='Введите целое число от 0 до 7' )
    if nomer == 0:
        break
    match nomer:
        case 1: lab1_main()
        case 2: lab2_main()
        case 3: lab3_main()
        case 4: lab4_main()
        case 5: lab5_main()
        case 6: lab6_main()
        case 7: lab7_main()
               