'''

Dona Maria precisa de um algoritmo especifico, que faça as seguintes decisões

1. se idade menor que 12, mostra mensagem "CRIANÇA"
2. se idade menor que 18, mostra mensagem "ADOLECENTE"
3. se idade menor que 60, mostra mensagem "ADULTO"
4. se idade não for nenhumas das acima, mostra mensagem "IDOSO"


'''

# entrada de informações

idade = 12

if idade <= 12:
    print("CRIANÇA") 
elif idade <= 18:
    print("ADOLECENTE, a DOR ele SENTE")
elif idade <= 60:
    print("ADULTO, Trabalhador CLT")
else:
    print("ANCIÃO")
