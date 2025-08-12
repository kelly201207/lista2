''' Faça um programa para o cálculo de uma folha de pagamento, sabendo que os descontos são do Imposto de Renda, 
que depende do salário bruto (conforme tabela abaixo) e 3% para o Sindicato e que o FGTS corresponde a 11% do Salário 
Bruto, mas não é descontado (é a empresa que deposita). O Salário Líquido corresponde ao Salário Bruto menos os 
descontos. O programa deverá pedir ao usuário o valor da sua hora e a quantidade de horas trabalhadas no mês. 
- Desconto do IR: - Salário Bruto até 900 (inclusive) - isento - Salário Bruto até 1500 (inclusive) - desconto de 5% 
- Salário Bruto até 2500 (inclusive) - desconto de 10% - Salário Bruto acima de 2500 - desconto de 20% Imprima na 
tela as informações, dispostas conforme o exemplo abaixo. No exemplo o valor da hora é 5 e a quantidade de hora é 220. 
Salário Bruto: (5 * 220)        
(-) IR (5%)                     
(-) INSS ( 10%)                 
FGTS (11%)                      
Total de descontos              
Salário Liquido                 
: R$ 1100,00 
: R$   55,00   
: R$  110,00 
: R$  121,00 
: R$  165,00 
: R$  935,00 '''

def calcular_folha_pagamento():
  
    valor_hora = float(input("Informe o valor da sua hora: R$ "))
    horas_trabalhadas = float(input("Informe a quantidade de horas trabalhadas no mês: "))

    salario_bruto = valor_hora * horas_trabalhadas

    if salario_bruto <= 900:
        ir = 0
        ir_percentual = 0
    elif salario_bruto <= 1500:
        ir = salario_bruto * 0.05
        ir_percentual = 5
    elif salario_bruto <= 2500:
        ir = salario_bruto * 0.10
        ir_percentual = 10
    else:
        ir = salario_bruto * 0.20
        ir_percentual = 20

    sindicato = salario_bruto * 0.03
    fgts = salario_bruto * 0.11
    inss = salario_bruto * 0.10

    total_descontos = ir + inss + sindicato

    salario_liquido = salario_bruto - total_descontos

    print(f"\nSalário Bruto: ({valor_hora:.2f} * {horas_trabalhadas})       : R$ {salario_bruto:8.2f}")
    print(f"(-) IR ({ir_percentual}%){' ' * (28 - len(str(ir_percentual)))}: R$ {ir:8.2f}")
    print(f"(-) INSS (10%){' ' * 23}       : R$ {inss:8.2f}")
    print(f"(-) Sindicato (3%){' ' * 18}  : R$ {sindicato:8.2f}")
    print(f"FGTS (11%){' ' * 27}         : R$ {fgts:8.2f}")
    print(f"Total de descontos{' ' * 17} : R$ {total_descontos:8.2f}")
    print(f"Salário Líquido{' ' * 20}    : R$ {salario_liquido:8.2f}")

calcular_folha_pagamento()
