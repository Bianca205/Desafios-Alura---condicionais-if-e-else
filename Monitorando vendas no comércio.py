"""
Bruno gerencia um pequeno comércio e quer saber qual produto teve o melhor desempenho de vendas no mês passado. Ele registrou a quantidade vendida de dois produtos: maçãs e bananas. Agora, ele precisa escrever um programa que identifique e exiba qual deles teve maior venda.
Crie um programa que receba o número de vendas dos dois produtos e exiba uma mensagem indicando qual deles vendeu mais. Se as quantidades forem iguais, exiba uma mensagem dizendo que houve empate.
"""
fruta_1 = int(input('Qtd de maçãs vendidas:'))
fruta_2 = int(input('Qtd de bananas vendidas:'))
if fruta_1 > fruta_2:
   print(f'As maçãs tiveram mais vendas com {fruta_1} maçãs vendidas')
elif fruta_2 > fruta_1:
        print(f'As bananas tiveram mais vendas com {fruta_2} bananas vendidas')
else:
    print('Houve empate nas vendas')
