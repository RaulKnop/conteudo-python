import math
area_pintar = int(input("Qual o Tamanho em metros quadrados da area a ser pintada? "))
litros_nsc = area_pintar / 6 * 1.1
latas = math.ceil(litros_nsc / 18)
galoes = math.ceil(litros_nsc / 3.6)
qtd_latas_grande = int(litros_nsc//latas)
restante = litros_nsc - (qtd_latas_grande * latas)
qtd_galoes = int(round(restante/galoes))
sit_3 = (qtd_latas_grande * latas) + (qtd_galoes * galoes)
#sit_3 = area_pintar = latas and galoes
desperdicio = float(round(area_pintar - (latas * 18),2))
desperdicio2 = float(round(area_pintar - (galoes * 3.6),2))
desperdicio3 = math.ceil(sit_3 - litros_nsc)
valor_latas = round(latas * 80)
valor_galoes = round(galoes * 25)

#Situação 1
print("Utilizando apenas latas de 18L você tem:")
print("Quantidade de Latas:",latas)
print("Valor total:R$",valor_latas)
print("Desperdicio:",desperdicio,"L")

#Situação 2
print("Utilizando apenas galões de 3.6L você tem:")
print("Quantidade de Latas:",math.ceil(galoes))
print("Valor total:R$",valor_galoes)
print("Desperdicio:",desperdicio2,"L")

#Situação 3
if sit_3 >= litros_nsc:
 print("Utilizando latas e galões você tem:")
 print("Quantidade de Latas:",qtd_latas_grande,"E",qtd_galoes)
 print("Valor total:R$",valor_latas + valor_galoes)
 print("Desperdicio: ",desperdicio3)
else:
    print("Você não atingiu a quantidade de tinta nescessaria!")


