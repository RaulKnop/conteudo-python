val_hr = int(input("Qual é o valor da sua hora trabalhada? "))
hr_trab = int(input("Quantas horas voçê trabalhou? "))
sal = hr_trab * val_hr
inss = (sal * 8) / 100
imp_renda = (sal * 11) / 100
sind = (sal * 5) / 100


print("Seu salário bruto é de",sal)
print("Voçê pagou",inss,"Ao Inss")
print("Voçê pagou",imp_renda,"De Imposto de Renda")
print("Voçê pagou",sind,"Ao Sindicato")
