import math
area_pintar = int(input("Qual o Tamanho em metros quadrados da area a ser pintada? "))
litros_nsc = area_pintar / 6 * 1.1
latas = math.ceil(litros_nsc / 18)
galoes = math.ceil(litros_nsc / 3.6)
#sit_3 = area_pintar = latas and galoes
desperdicio = math.ceil(area_pintar - (latas * 18))
desperdicio2 = math.ceil(area_pintar - (galoes * 3.6))
#desperdicio3 = math.ceil(sit_3)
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
sobra_tinta = 0

if latas//1 != latas:
    latas = latas//1
    galoes =(litros_nsc -(latas * 18)) / 3.6
    if galoes // 1 != galoes:
        galoes = galoes//1 + 1
        sobra_tinta = (galoes * 3.6 + latas * 18)

print("Utilizando latas e galões você tem:")
print("Quantidade de Latas:",latas,"E",galoes)
print("Valor total:R$",valor_latas + valor_galoes)
print("Desperdicio: ",sobra_tinta)


