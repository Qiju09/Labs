from random import*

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

function = dict()

def main()->None:
    while True:
        func = f_input(type=int,\
                    string='Введите номер задания (1-10) или 0 для возврата в меню: ',\
                    errStr='Введите целое число, большее или равное нулю',\
                    key=lambda x: x>=0)
        if func == 0:
            break
        elif func in function:
            function[func]()
            print('\n')
        else:
            print('Такого задания нет.')
if __name__ == '__main__':
    main()