#1
# nome='Arthur'
# idade=19
# cidade='Niteroi'
# print('Seu nome e',nome,'e sua idade e',idade,'e sua cidade e',cidade)



#2
# nome='Arthur'
# idade=19
# print(f'Meu nome e {nome} e minha idade e {idade}')



#3
# inteiro=int(1)
# decimal=float(1)
# texto=str('oi')
# logico=bool('sim' == 'sim')
# logico1=bool('nao' == 'sim')
# print(inteiro)
# print(decimal)
# print(texto)
# print(logico)
# print(logico1)


#4
# nome=input('Digite seu nome:')
# print('Bem-vindo(a)',nome,'!')



#5
# nome=input('Digite seu nome:')
# idade=input('Digite sua idade:')
# print(nome,'possui',idade,'anos')



#6
# n1=int(input('Digite um numero inteiro:'))
# n2=int(input('Digite outro numero inteiro:'))
# print(n1+n2)



#7
# salario=float(input('Digite seu salario:'))
# print(salario*2)



#8
# n1=float(input('Digite um numero:'))
# n2=float(input('Digite outro numero:'))
# print(n1+n2)
# print(n1-n2)
# print(n1*n2)
# print(n1/n2)



#9
# n1=float(input('Digite um numero:'))
# n2=float(input('Digite outro numero:'))
# print(n1//n2)
# print(n1%n2)
# print(n1**n2)



#10
# resultado=int(input('digite o resultado de 2+3*4:'))
# if resultado == 11:
#     print('Acertou!')
# else:
#     print('2+3*4 e igual a 11, porque o * tem que faze primeiro como o /, entao como ele precisa se feito primeiro virar 2*4, ao inves de 2+3, 2*4 virar 8, que 8+3 virar 11. entao nao e ',resultado)




#11
# resultado=int(input('digite o resultado de (2+3)*4:'))
# if resultado == 20:
#     print('Acertou!')
# else:
#     print('Diferente do ultimo que 2=3*4 e 11, esse e 20, porque disso?. porque o () ele tem que se feito antes do * e /, entao dessa vez realmente precisa faze 2+3 primeiro e depois 5*4 que virar 20, ao inves de' , resultado)



#12
# produto=input('Digite o nome do produto:')
# quantidade=int(input('Digite a quantidade:'))
# preco_unitario=float(input('Digite o preco unitario:'))
# print(produto)
# print(quantidade)
# print(preco_unitario)
# print(preco_unitario*quantidade)



#13
# nota1=float(input('Digite a primeira nota do aluno:'))
# nota2=float(input('Digite a segunda nota do aluno:'))
# resultado=nota1+nota2
# print(resultado/2)

# produto=input('Digite o nome do produto:')
# quantidade=int(input('Digite a quantidade:'))
# preco_unitario=float(input('Digite o preco unitario:'))
# print(produto)
# print(quantidade)
# print(preco_unitario)
# print(preco_unitario*quantidade)


#14
# idade=int(input('Digite sua idade:'))
# if idade <18:
#     print('Menor de idade')
# else:
#     print('Maior de idade')



#15
# numero=float(input('Digite um numero:'))
# if numero <0:
#     print('Negativo')
# elif numero >0:
#     print('Positivo')
# else:
#     print('Zero')



#16
# numero=int(input('Digite um numero inteiro:'))
# if numero % 2 == 0:
#     print('Par')
# else:
#     print('Impar')



#17
# nota=float(input('Digite a nota do aluno:'))
# if nota >5:
#     if nota <=10:
#         print('Aprovado')
# elif nota >=0:
#     print('Reprovado')



#18
# n1=float(input('Digite um numero:'))
# n2=float(input('Digite outro numero:'))
# n3=float(input('Digite outro numero:'))
# if numero1 > numero2 and numero1 > numero3:
#     print('O primeiro numero e maior', numero1)
# elif numero2 > numero1 and numero2 > numero3:
#     print('O segundo numero e maior', numero2)
# elif numero3 > numero1 and numero3 > numero2:
#     print('O terceiro numero e maior', numero3)
# else:
#     print('Algums numeros e igual ou todos sao igual!')



#19
# valor=float(input('Digite o valor da comprar:'))
# if valor <= 100:
#     print('O valor final da compra e de:',valor)
# elif valor <=500:
#     print('O valor final da compra e de:',valor/10*9)
# else:
#     print('O valor final da compra e de:',valor/10*8)



#20
# idade=int(input('Digite sua idade:'))
# if idade >=60:
#     print('Idoso')
# elif idade >=18:
#     print('Adulto')
# elif idade >=13:
#     print('Adolescente')
# elif idade >=0:
#     print('Crianca')



# #21
# usuario=input('Digite seu usuario:')
# senha=input('Digite sua senha:')
# if usuario == 'admin' and senha == '1234':
#     print('Acesso permitido')
# else:
#     print('Acesso negado')



#22
# n1=float(input('Digite um numero:'))
# n2=float(input('Digite outro numero:'))
# operacao=input('Escolhe uma dessas operacao:(+,-,*,/):')
# if operacao == '+':
#     print(n1+n2)
# elif operacao == '-':
#     print(n1-n2)
# elif operacao == '*':
#     print(n1*n2)
# elif operacao == '/':
#     print(n1/n2)



#23
# nome=str(input('Digite o nome de usuario:'))
# if nome == 'admin' or nome == 'professor':
#     print('Acesso permitido!')
# else:
#     print('Acesso negado!')


#24
# letra=input('Digite uma letra:')
# if letra in 'aeiou':
#     print('Vogal')
# elif letra in 'bcdfghjklmnpqrstvwxyz':
#     print('Consoante')



#25
# idade=int(input('Digite sua idade:'))
# documento=input('Digite se tem documento(sim ou nao):')
# if idade >=18 and documento == 'sim':
#     print('Entrada permitida!')
# elif idade >=18 and documento == 'nao':
#     print('Entrada negada!')
# elif idade <18 and documento == 'sim':
#     print('Entrada negada!')
# elif idade <18 and documento == 'nao':
#     print('Entrada negada!')



#26
# algo=input('Digite algo:')
# if algo in 'abcdefghijklmnopqrstuvwxyz':
#     print('Letra',algo)
# elif algo in '0123456789':
#     print('Numero',algo)
# else:
#     print('Outro simbolo')



#27
# usuario=input('Digite seu usuario:')
# senha=input('Digite sua senha:')
# if usuario == 'admin' or usuario == 'user' and senha == '1234':
#     print('Acesso permitido')
# else:
#     print('Acesso negado')



#28
# numero=int(input('Digite um numero:'))
# if numero >=1 and numero <=10:
#     print('Esta entre 1 e 10')
# else:
#     print('Nao esta entre 1 e 10')
# if numero ==5 or numero ==7:
#     print('E 5 ou 7')
# else:
#     print('Nao e 5 nem 7')



#29
# placa=input('Digite a placa (ex:ABC1234):')
# letras='abcdefghijklmnopqrstuvwxyz'
# numeros='0123456789'
# if (len(placa) == 7 and
#     placa[0] in letras and
#     placa[1] in letras and
#     placa[2] in letras and
#     placa[3] in numeros and
#     placa[4] in numeros and
#     placa[5] in numeros and
#     placa[6] in numeros):
#     print('Placa valida!')
# else:
#     print('Placa invalida!')



#30
# cargo=input('Digite o cargo (admin,editor ou visitante):')
# acao=input('Digite a açao (ler,editar ou excluir):')
# if (cargo == 'admin' and acao in ('ler','editar','excluir')) or (cargo == 'editor' and acao in ('ler','editar')) or (cargo == 'visitante' and acao == 'ler'):
#     print('Ação permitida!')
# else:
#     print('Ação negada!')



#31
# interesse=input('Digite seu interesse (tecnologia,arte ou esportes):')
# nivel=input('Digite seu nivel (iniciante ou avançado):')
# if interesse in ('tecnologia','arte') and nivel == 'iniciante':
#     print('Curso basico')
# elif interesse in ('tecnologia','arte') and nivel == 'avançado':
#     print('Curso avançado')
# else:
#     print('Curso geral')



#32
# senha=input('Digite uma senha:')
# tem_numero=('0' in senha or '1' in senha or '2' in senha or '3' in senha or '4' in senha or '5' in senha or '6' in senha or '7' in senha or '8' in senha or '9' in senha)

# if len(senha) >= 6 and tem_numero:
#     print('Senha valida!')
# else:
#     print('Senha invalida!')
