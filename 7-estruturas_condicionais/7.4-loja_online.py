# Solicitando o saldo disponível e o total da compra ao usuário
saldo_conta = float(input("Digite o saldo disponível na conta R$: "))
valor_compra = float(input("Digite o valor total da compra R$: "))

# 1º nível de checagem: O saldo é suficiente?
if saldo_conta >= valor_compra:
    print("Pagamento aprovado")

    # 2º nível de checagem: frete grátis acima de R$100,00
    if valor_compra >= 100:
        print("Parabéns! Sua compra atingiu R$100,00 - você ganhou frete grátis!")

    else:
        print("Compra aprovada. Taxa de frete padrão: R$15,00")

else:
    diferenca = valor_compra - saldo_conta
    diferenca_br = f"{diferenca:.2f}".replace(".",",")
    print(f"Transação Recusada: Saldo insuficiente. Faltam R$ {diferenca_br}")