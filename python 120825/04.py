'''Faça um Programa que verifique se uma letra digitada é vogal ou consoante.'''

letra = input("Digite uma letra: ").lower()

if len(letra) == 1 and letra.isalpha():
    
    if letra in 'aeiou':
        print("A letra digitada é uma **vogal**.")
    else:
        print("A letra digitada é uma **consoante**.")
else:
    print("Entrada inválida. Por favor, digite apenas uma letra do alfabeto.")
