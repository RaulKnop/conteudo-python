tamanho_mb = float(input("Me fale um tamanho de um arquivo em megabytes "))
vel_mb = float(input("Me fale uma velocidade de internet em Megabytes por segundo "))
calculo = tamanho_mb / vel_mb
resp = calculo / 60
print("O download do arquivo vai demorar",round(resp,2),"minutos! ou",round(calculo,2),"segundos")