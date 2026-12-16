#!python3
# Comentário para que o interpretador saiba que se trata
# de um sript python
#!python3

# TESTES BÁSICOS E INICIAIS COM COMPORTAÇÃO DE MÓDULOS E PACOTES
# imprime na tela a mensagem:
print('Bem Vindo!')

# importação de pacote externo
import pacote.sub.arquivo

# Nome do módulo impresso através de uma variável builtin
print(__name__)
# Nome do pacote impresso através de uma variável builtin
print(__package__)

# Outra forma de importar um arquivo para a anterior:
# import tipos.variaveis ANÁLOGA
# from tipos import variaveis, basicos, lista, tuplas, conjuntos, dicionario

# ATRIBUIÇÃO DE VARIÁVEIS
# identificador atribuição valor
a = 21
b = 4.4
x = """ Teste de string ou comentário """
texto = """Sua idade é..."""

print(a+b)

# Erro de tipo: Não da pra concatenar implicitamente uma
# string com inteiro!
# print(a + x)

# Exemplo de concatenação com função str()
print(texto + str(a))
# ou
print(f'{texto}{a}')

#Exemplo curioso...
print(5*'OI')

# Em python não existem constantes! É uma convenção utilizar
# identificadores miúsculas para eles.
PI = 3.14

# Escritas na tela podem armazenar em variaveis
# raio = input('Informe o raio = ')
# Armazenando em um tipo específico!
raio = int(input('Informe o raio = '))
# raio = float(input('Informe o raio = '))
# Resultado
# area = PI * raio * raio

# Usando a função de potência
area = PI * pow(raio, 2)

# Imprime o tipo da variável:
print(type(raio))
print(type(area))

# Resultado
print(f'O resultado é {area} m2.')

# TIPOS DE VARIÁVEIS:
print(type(1)) # int
print(type(5.1)) # float
print(type('texto')) # str
print(type(False)) # bool
print(type(True)) # bool

#LISTAS
nums = [1, 2, 3, 4, 5]

# Verificando o tipo:
print(type(nums)) # list

# Imprimindo lista
print(nums)

# Adicionando itens à lista
nums.append(6)

# Imprimindo lista
print(nums)

# Imprimindo tamanho da lista
print(len(nums))

# Alterando valor pelo índice:
nums[0] = 1000
# OU - Insere sem remover deslocando o resto para a direita!
nums.insert(0, 2000)
# Imprimindo para verificar:
print(nums)

# Forma de obter o último elemento, na lógica de trás para frente
print(nums[-1])
# Penúltimo:
print(nums[-2])

# TUPLAS
# Tuplas são imutáveis!
nomes = ('Nome1', 'Nome2', 'Nome3', 'Nome4')

# Verifique o nome do tipo de dado
print(type(nomes))

# Verifica a presença com true or false
print('Nome1' in nomes)
# !=
print('nome1' in nomes)

# Acessando um elemento ou uma sequência deles:
print(nomes[0])
print(nomes[1:3])
print(nomes[1:-1])
print(nomes[:-2])

# Observação: Isso ainda é considerado string
teste = ('Precisa de uma vírgula para ser considerada tpupla' )
# Verificando
print(type(teste))

# CONJUNTOS OU SETS
# Não permite elementos iguais! Não é indexado!
print({1,2,3,4,54,6})
# Verificando tipo
print(set({1,2,3,4,54,6}))

# Testes em variáveis
conj = {45, 46, 47, 48}
print(conj)
print(len(conj))

# Testando com erros:
x = {4, 4} # CONSIDERA APENAS 1 DOS 4
# print(x[0]) -- Erro

# DICIONARIOS
# Relação entre Chave - Valor
aluno = {
        'nome' : 'Pedro',
        'Nota' : 23.1,
        'Ativo': True}

# Verificando o tipo:
print(type(aluno))

# Acessando:
print(aluno['nome'])
print(aluno['Nota'])
print(aluno['Ativo'])

# Verifique a quantidade de chaves - valor no dict:
print(len(aluno))

# OPERADORES UNÁRIOS
# Negação
print(not False)
print(not True)

# Valores Negativos: -- Não é decremento! Não existe incremento nem decremento na linguagem python!
y = 8
print(-y)
print(--y)
print(---y)

# OPERADORES ARITMÉTICOS
x = 10
y = 2

# Soma
print(x + y)
# Subtração
print(x - y)
# Multiplicação
print(x * y)
# Divisão
print(x / y)
# Módulo da divisão - Resto
print(x % y)

# OPERADORES RELACIONAIS

x = 70
y = 900
# Maior
print(x > y)
# Maior ou igual
print(x >= y)
# Menor
print(x < y)
# Menor ou igual
print(x <= y)
# Iguais
print(x == y)
# Diferentes
print(x != y)

# Observação: compara-se os tipos também!
print('5' != 5) # True sempre

# Atribuição - Tipos Dinâmicos - Em Python variáveis podem ter um tipo e depois armazenar dado de outro.
padrao = 'normal'
print(type(padrao))
padrao = 2
print(type(padrao))
print(padrao)

resultado = 110
print(resultado)
# Atribuição Aditiva:
resultado += 1 # resultado = resultado + 1
print(resultado)
# Atribuição Subtrativa:
resultado -= 1
print(resultado)
# Atribuição Multipicativa:
resultado *= 2
print(resultado)
# Atribuição Divisiva:
resultado /= 2
print(resultado)
# Atribuição Modular:
resultado %= 10
print(resultado)

# OPERADORES LÓGICOS

a1 = True
a2 = False
a3 = True

# Conjunção
print(a1 and a2 and a3)
a2 = True
print(a1 and a2 and a3)

a1 = False
a2 = False
a3 = False

# Disjunção:
print(a1 or a2 or a3)
a2 = True
print(a1 or a2 or a3)

# Equiv.
print(a1 == a3)

# Não Equiv. ou XOR
print(a1 != a2)

# nEGAÇÃO
print(not a2)

# Combinando-os:
print(not a1 and a2 or a3 or 1 < 2)

# OPERADORES TERNÁRIOS - "Três partes"
chove = True
saioDeCasa = False
status = 'Leve um guarda-chuva' if chove and saioDeCasa else 'Então de boa'
print(status)
chove = True
saioDeCasa = True
status = 'Leve um guarda-chuva' if chove and saioDeCasa else 'Então de boa'
print(status)

# ESTRUTURAS DE CONTROLE
# SELEÇÃO
nota = float(input('iNFORME SUA NOTA: '))

if nota >= 90:
    print("Aprovadíssimo(a)!")
elif nota >= 60:
    print("Aprovado, parabéns.")
else:
    print(f"Em Recuperação - Nota: {nota}")
    if(nota < 30):
        print("Desista logo.")

# Ainda sobre avaliação dos valores como True or False
# Qualquer identificador com string não vazia, true
text = """Textinho"""
if text:
    print("091")
# String vazia não existe, false - Espaço em branco tbm é verdadeiro!!
text = """"""
if text:
    print("10")
# Número zero absoluto é falso, todos os demais: True
if 0:
    print("2")
if -0.0111:
    print("3")
# Lista vazia é falsa!
lista = []
if not lista:
    print("123")
# Conj vazio é falso!
conjunto = {}
if not conjunto:
    print("1234")

# LAÇO DE REPETIÇÃO
# 0 a N-1
for i in range(10):
    print(i)
# K a N
for i in range(1, 11):
    print(i)
# K a N no passo P
for i in range(1, 11, 2):
    print(i)
# K a N no passo P decrescendo
for i in range(100, 11, -2):
    print(i)

nums = [1, 2, 3, 4, 5, 6]
# Loops com listas
for n in nums:
    print(n,)
    print(n, end=', ')
    print(n, end=' ')
    # End adiciona simbolo entre os prints

texto = 'Laço percorrendo uma string'
for letra in texto:
    print(letra)

# Laço percorrendo um conjunto set
for n in {1, 2, 3, 4, 5}:
    print(n)

# Laço percorrendo um dictionary
produto = {'nome': 'Lápis', 'Preço': 12.7}
for atrib in produto:
    print(atrib, produto[atrib])
# OU
for atrib, valor in produto.items():
    print(atrib, valor)
# Apenas valores:
for valor in produto.values():
    print(valor)
# Apenas atributos:
for atrib in produto.keys():
    print(atrib)

# Laço While - Roda enquanto expressão for verdadeia, simples!
x = 0
while x != -1:
    x = int(input('Informe o -1 para sair: '))

print("#Exemplo: Imprime de 10 a 1")
x = 10
while(x):
    print(x)
    x -= 1

# OUTROS EXEMPLOS:
pessoas = ['P1', 'P2', 'P3']
sobrenomes = ['S1', 'S2', 'S3']
for i in pessoas:
    for j in sobrenomes:
        print(f'{i} {j}')

# Define uma classe vazia! - pass
for i in [1, 2, 3, 4]:
    pass

# Imprime apenas os pares:
for i in range(0, 20):
    if i % 2:
        continue
    print(i)

# Para em i == 5 qubrando o laço.
for i in range(1, 11):
    if i == 5:
        break
    print(i)


