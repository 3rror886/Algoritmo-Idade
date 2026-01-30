'''
Operadores Relacionais

Igual
== (1 == 1 TRUE) | (2 == 1 FALSE)

Diferente
! = (1 != 1 FALSE) | (2 != 1 TRUE)

Menor que
< = (1 < 1 FALESE) | (2 < 1 FALSE)

Maior que
> = (1 > 1 FALSE) | (2 > 1 TRUE)

Menor ou igual a
<= = (1 <= 1 TRUE) | (2 <= 1 FALSE )

Maior ou igual a

>= = (1 >= 1 TRUE) | (2 >= 1 TRUE)

Operadores Lógicos

and (E) (1 == 1 and 2 == 1 FALSE)

or (OU) (1 == 1 or 2 == 1 TRUE)
'''
mensagem = "Bem vindo novamente as lojas Top, a sua loja favorita!"
produto = input("digite o produto ")
quantia = input("Digite a quantidade ")

print(mensagem)
print("Sobre o produto")

if int(quantia) > 0:
    print("produto ainda em estoque, não perca essa oportunidade")
else:
    print("É uma pena você chegou tarde de mais, mas não se preocupe, aproveite as outras ofertas, teremos mais em estoque em breve!")