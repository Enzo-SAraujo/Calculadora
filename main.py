while True:
    o = input('Escreva uma operação matemática: [adição/subtração/multiplicação/divisão] ').lower()
    n1 = int(input('Número 1: '))
    n2 = int(input('Número 2: '))
    def operações(a, b):
         if o == 'adição':
             s = a + b
             print(s)
         elif o == 'subtração':
             s = a - b
             print(s)
         elif o == 'multiplicação':
             s = a * b
             print(s)
         elif o == 'divisão':
             s = a / b
             print(s)

    operações(n1, n2)
