tem_ingresso = True
tem_documento = True

# Dupla validação com operador and
if tem_ingresso and tem_documento:
    print("Entrada liberada no show!")
else:
    print("Entrada negada")


# Com IF ANINHADO
if tem_ingresso:
    if tem_documento:
        print("Entrada Liberada! Bom Show!")
    else:
        print("Apresente um documento com foto para entrar")

else:
    print("Você precisa comprar o ingresso primeiro!")