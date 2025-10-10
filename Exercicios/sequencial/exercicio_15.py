val_hr = float(input("Qual é o valor da sua hora trabalhada? "))
hr_trab = int(input("Quantas horas voçê trabalhou? "))
sal = round(hr_trab * val_hr,2)
inss = round(sal * 0.08,2)
imp_renda = round(sal * 0.11,2)
sind = round(sal * 0.05,2)
salario_lqd = sal - inss - imp_renda - sind


print("Seu salário bruto é de",sal)
print("Voçê pagou",inss,"Ao Inss")
print("Voçê pagou",imp_renda,"De Imposto de Renda")
print("Voçê pagou",sind,"Ao Sindicato")
print("Seu salario liquido é de R$",salario_lqd)
