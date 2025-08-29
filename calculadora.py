
while True:
    numero_1 = input('Digite o primeiro número: ')
    numero_2 = input('Digite o segundo número: ')
    operador = input('Digite o operador (+-/*): ')
    numeros_validos = None
    num1 = 0
    num2 = 0


    try:
        num1 = float(numero_1)  
        num2 = float(numero_2)  
        numeros_validos = True
    except:
    
        if numeros_validos is None:
            print('Um ou ambos os números digitados são invalidos') #verificação se os número são válidos 
            continue
            
        operador_correto = '+-/*'

        if operador not in operador_correto:
            print('Você digitou um operador que não é valido') #verificação se os operadores são corretos
            continue
            
        if len(operador) > 1:
            print('Digite apenas um operador por cálculo')
            continue
        
        
        
    print('Seu cálculo está sendo gerado')
    if operador == '+':
        print(num1 + num2)
    elif operador == '-':
        print(num1 - num2)
    elif operador == '/':
        print(num1 / num2)
    elif operador == '*':
        print(num1 * num2)


    sair = input('Você deseja sair? [s]im: ').lower().startswith('s')
    
    if sair is True:
        break