from random import randint,choice
print('Рандомайзер паролей')
password=''
Matrix=''
latinM='QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm'
cyrillicM='йцукенгшщзхъфывапролджэячсмитьбюЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ'
digitM='0123456789!'
n=int(input('введи количество знаков в пароле: ',))
if n>0:
    print('1 - да ; 0 - нет')
    digitsOn=int(input('использовать цифры? ',))
    latinOn=int(input('использовать латинские буквы? ',))
    cyrillicOn=int(input('использовать кириллицу? ',))
    if digitsOn ==   1:
        Matrix+=str(digitM)
    if latinOn ==    1:
        Matrix+=str(latinM)
    if cyrillicOn == 1:
        Matrix+=str(cyrillicM)
    for i in range(n):
        part=choice(Matrix)
        password+=str(part)
    if Matrix=='':
        print('Генерация прервана, параметры не указаны.')
    else:
        print('Результат генерации пароля:')
        print(password)
else:
    print('длина пароля невозможна.')
