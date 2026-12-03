from random import randint,choice
print('Рандомайзер паролей')
digits=False
latin=False
cyrillic=False
flag=False
password=''
latinM='QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm'
cyrillicM='йцукенгшщзхъфывапролджэячсмитьбюЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ'
digitM='0123456789!'
n=int(input('введи количество знаков в пароле: ',))
print('1 - да ; 0 - нет')
digitsOn=int(input('использовать цифры? ',))
latinOn=int(input('использовать латинские буквы? ',))
cyrillicOn=int(input('использовать кириллицу? ',))
if digitsOn ==   1:
    digits =   True
if latinOn ==    1:
    latin =    True
if cyrillicOn == 1:
    cyrillic = True
if digits==False and latin==False and cyrillic==True:
    for i in range(n):
        part=choice(cyrillicM)
        password+=str(part)
elif digits==False and latin==True and cyrillic==False:
    for i in range(n):
        part=choice(latinM)
        password+=str(part)
elif digits==False and latin==True and cyrillic==True:
    Matrix=str(latinM)+str(cyrillicM)
    for i in range(n):
        part=choice(Matrix)
        password+=str(part)
elif digits==True and latin==False and cyrillic==False:
    for i in range(n):
        part=randint(0,9)
        password+=str(part)
elif digits==True and latin==False and cyrillic==True:
    Matrix=str(digitM)+str(cyrillicM)
    for i in range(n):
        part=choice(Matrix)
        password+=str(part)
elif digits==True and latin==True and cyrillic==False:
    Matrix=str(digitM)+str(latinM)
    for i in range(n):
        part=choice(Matrix)
        password+=str(part)
elif digits==True and latin==True and cyrillic==True:
    Matrix=str(digitM)+str(latinM)+str(cyrillicM)
    for i in range(n):
        part=choice(Matrix)
        password+=str(part)
else:
    print('результат: DaPosholyanhui228!708')
    flag=True
if n>0 and flag == False:
    print('Результат генерации пароля:')
    print(password)
elif n<=0:
    print('размер пароля не указан.')
