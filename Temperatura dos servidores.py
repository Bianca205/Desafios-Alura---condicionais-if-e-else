'''
Lucas trabalha em TI e precisa garantir que a temperatura de uma sala de servidores não ultrapasse 25°C. Ele quer um programa que receba a temperatura atual como entrada e, se necessário, exiba uma mensagem de alerta.
'''
temp = int(input("Informe a temperatura atual: "))
if temp > 25:
    print("Alerta: A temperatura está acima do limite recomendado para os servidores!")
else:
    print("A temperatura está dentro do limite recomendado")
