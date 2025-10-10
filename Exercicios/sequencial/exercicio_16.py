import math
area_pintar = int(input("Qual o Tamanho em metros quadrados da area a ser pintada? "))
l_nescessarios = area_pintar / 3
lata_tinta = math.ceil(l_nescessarios / 18)
val = math.ceil(lata_tinta * 80)
print("Voçê precisara de",math.ceil(lata_tinta),"latas de tinta")
print("Isso dara em R$",val)
# 1 litro a cada 3 metros
# a lata custa R$80
