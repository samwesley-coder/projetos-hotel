diarias = int(input('Quantas diárias você quer? '))
preço = float(100)
conta = diarias * preço
print(f'Você irá pagar o valor total de {conta}R$.')
# Conta do valor total com base na quantidade de diárias
if diarias >=5:
    desconto = conta * 15/100
    total = conta - desconto
    print(f'Você ganhou um desconto de 15%! Agora você vai pagar somente {total:.2f}R$!')
else:
    print('Desconto somente a partir de 5 diárias em diante.')
