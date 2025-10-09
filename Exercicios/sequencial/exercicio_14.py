peso_peixes = float(input("Qual o peso da sua carga "))
peso_maximo = 50
valor_multa = 10

if peso_peixes > peso_maximo:
    excesso = peso_peixes - peso_maximo
    multa = excesso * valor_multa
    print("Peso maximo excedido por",excesso)
    print("Sua multa é R$",multa)
else:
     print("Voçê não passou do limite de peso permitido")