conta = float(input("Digite o valor da conta: "))
gorjeta = float(input("Digite a porcentagem da gorjeta:"))
pessoas = int(input("Digite o número de pessoas: "))
valor_gorjeta = conta * gorjeta / 100
total_gorjeta = conta + valor_gorjeta
quanto_cada_um_paga = total_gorjeta / pessoas
print(f"quanto cada um paga: R${quanto_cada_um_paga:.2f}")
print(f"Total com gorjeta: R${total_gorjeta:.2f}")