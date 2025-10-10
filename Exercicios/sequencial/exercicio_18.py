tamanho_mb = float(input("Me fale um tamanho de um arquivo em megabytes "))
vel_mb = float(input("Me fale uma velocidade de internet em Megabites por segundo "))
sec = tamanho_mb / vel_mb
minuto = sec / 60
print("O download do arquivo vai demorar",round(minuto,2),"minutos ou",round(sec,2),"segundos!")