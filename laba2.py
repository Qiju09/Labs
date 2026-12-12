from math import*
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

def f1():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if x**2+y**2<=1 and (y<=sin(x) or y<=-(x**2)):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[1] = f1

def f2():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if x<=10 and x>=-10 and ((x==0 and y==0)or(x>0 and y<=1/x and y<=x**3)or(x<0 and y>=1/x and y>=x**3)):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[2] = f2

def f3():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if x**2+y**2<=1 and ((x<=0 and y<=-x**2)or(x>0 and y>=0 and y<=sqrt(x))):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[3] = f3

def f4():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if x**2+(1-y)**2<=1 and ((x>=0 and x<=(acos(1-y)-sqrt(2*y-y**2)))or(x<=0 and x<=(-acos(1-y)+sqrt(2*y-y**2)))):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[4] = f4

def f5():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if y<=2*cos(x)and (y>=pow(e,x)or (y<=x-1 and y>=0)):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[5] = f5

def f6():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if y<=1+cos(x) and ((x<=0 and y>=pow(e,x) and y>=-x-1) or (x>=0 and y<=pow(e,x) and y>=tan(x))):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[6] = f6

def f7():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if x>=0 and y<=2 and ((y<=-x+2 and y>=pow(x,2))or (y>=-x+2 and y<=pow(x,2) and y<=-x+4 and y>=sin(x- pi/2))):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[7] = f7

def f8():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if y<=sin(x) and (y>=pow(x,2) or (y>=-x+2 and y>=0.6)):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[8] = f8

def f9():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if y<=cos(x) and ((x<=0 and ((y<=pow(x,3)and y>=-x-1)or(y<=-x-1 and y>=0))or(x>0 and(y>=pow(x,3)and y<=sqrt(x))or(y>=-0.6 and x>=1)))):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[9] = f9

def f10():
    x = f_input(type=float,string='Введите координату X: ')
    y = f_input(type=float,string='Введите координату Y: ')
    if pow(x,2)+pow(y,2)<=1 and ((y<=x and y>=0)or(y>=x and y<=0)or(y>=-x and x<=0)or(y<=-x and x>=0)):
        print(f'Точка [{x},{y}] принадлежит закрашенным областям.')
    else:
        print(f'Точка [{x},{y}] не принадлежит закрашенным областям.')
function[10] = f10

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