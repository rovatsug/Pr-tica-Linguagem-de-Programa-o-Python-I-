# FUNÇÕES

# Função sem parametros de entrada nem ações internas:
def saudar():
    pass

def saudar():
    print("OLAAAA")

saudar()

# No caso da função ser definida no móduloX, seu
# "chamamento" precisa ocorrer da seguinte forma:
# from móduloX import pacoteY
# pacoteY.saudar()

#Função identificador com mais de um nome usando '_' com parâmetros:
def saudar_com_nome(nome):
    print(f'OLAAAA {nome}. Tudo bem?')

saudar_com_nome("Gustavo Richter")

#Função com param. padrão (caso vazio)
def saudar_com_nome(nome = 'cara'):
    print(f'OLAAAA {nome}. \n Tudo bem?')

saudar_com_nome()

#Função com apenas um dos parametros preenchidos
def saudar_com_nome(nome = 'cara', idade = 18):
    print(f'OLAAAA {nome}. \n Tudo bem? VC nem parece ter {idade}')

saudar_com_nome(idade = 21)

# Dica: Caso você queira que um trecho de código só seja executado
# pelo arquivo que deu inicio na aplicação:
if __name__ == '__main__':
    print('PRINCIAL!!!')

# Sempre lebre-se da precedência das operações! As variáveis sempre estão
# atreladas a um escopo! Neste exemplo, os x's são variáveis diferentes!
def soma_e_multi(a=10, b=2, x=3):
    return a + b * x
x = soma_e_multi()
print(x)

# ARGUMENTOS
# Lista de valores << similar aos ponteiros em C >>
def soma(*nums):
    total = 0
    for n in nums:
        total += n
    return total

s = soma(1, 2, 3, 4, 5, 6, 7, 8)
print(s)

# Argums Nomeados
def resultado_final(**kwargs):
    status = 'aprovado' if kwargs['nota'] >= 60 else 'reprovado'
    return f'{kwargs['nome']} foi {status}'

res = resultado_final(nome='Pedro', nota=100)
print(res)

# FUNCIONAL
# COMO ARMAZENAR UMA FUNÇÃO DENTRO DE UMA VARIÁVEL!
def somar(a=1, b=2):
    return a+b

sum = somar
print(sum(10, 45))

# COMO PASSAR FUNÇÃO COMO PARÂMETRO!
def op_aritmetica(fn, a=1, b=2):
    return fn(a, b)

def subtra(a=1, b=1):
    return a-b

print(op_aritmetica(sum, 45, 90))
print(op_aritmetica(subtra, 45, 90))

# Como fazer uma função retornar outra!
def soma_parcial(a):
    def concluir_soma(b):
        return a + b
    return concluir_soma

fn = soma_parcial(10)
resultado_final = fn(12)
print(resultado_final)
# OU
resulta_final = soma_parcial(10)(12)
print(resultado_final) # Tornando a execução final, tardia!

# FUNÇÕES MAP E REDUCE
notas = [1.1, 3.2, 5.4, 7]

# Opção1: Como adicionar 1.5 a todas as notas?
for i, nota in enumerate(notas):
    notas[i] = nota + 1.5

print(notas)

# Opção2: Como adicionar 1.5 a todas as notas?
def nota_adicional(nota):
    return nota + 1.5

notas_finais = list(map(nota_adicional, notas))
print(notas_finais)

# Opção3: Como adicionar delta a todas as notas?
def somar_delta(delta):
    def calc(nota):
        return nota + delta
    return calc
notas_finais = list(map(somar_delta(1.5), notas))
print(notas_finais)

# Somar todas as notas dos alunos sem laço de repetição!
from functools import reduce

def somar(a, b):
    return a+b

total = reduce(somar, notas, 0)
print(total)

#LAMBDAS
alunos = [
    {'nome': 'nome1', 'nota' : 1},
    {'nome': 'nome2', 'nota' : 2},
    {'nome': 'nome3', 'nota' : 3},
    {'nome': 'nome4', 'nota' : 4},
    {'nome': 'nome5', 'nota' : 5}
]


aluno_aprovado = lambda aluno: aluno['nota'] >= 3
obter_nota = lambda aluno: aluno['nota']
somar = lambda a, b: a + b

alunos_aprovados = list(filter(aluno_aprovado, alunos))
notas_alunos_aprovados = list(map(obter_nota, alunos_aprovados))
total = reduce(somar, notas_alunos_aprovados, 0)

print(notas_alunos_aprovados)
print(total)
media = total / len(alunos_aprovados)
print(f'media = {media}')

# COMPREHENSION
alunos = [
    {'nome': 'nome1', 'nota' : 1},
    {'nome': 'nome2', 'nota' : 2},
    {'nome': 'nome3', 'nota' : 3},
    {'nome': 'nome4', 'nota' : 4},
    {'nome': 'nome5', 'nota' : 5}
]

aluno_aprovado = lambda aluno: aluno['nota'] >= 3
obter_nota = lambda aluno: aluno['nota']
somar = lambda a, b: a + b

alunos_aprovados = [aluno['nota'] for aluno in alunos]
print(alunos_aprovados)

# Apenas os com nota maior ou igual a 3.
alunos_aprovados = [aluno for aluno in alunos if aluno['nota'] >= 3]
print(alunos_aprovados)
notas_alunos_aprovados = [aluno['nota'] for aluno in alunos_aprovados]
print(notas_alunos_aprovados)

somar = lambda a, b: a + b
total = reduce(somar, notas_alunos_aprovados, 0)
print(total / len(alunos_aprovados))

# CLASSES
# Classe vazia;
class Produto:
    pass

# Duas instâncias de produtos!
p1 = Produto()
p2 = Produto()

# Função chamada __init__ usada para instanciar os dados de um objeto;
class Produto:
    def __init__(self, nome, preco = 3.45, desc=0):
        self.nome = nome
        self.preco = preco
        self.desc = desc
    #Faz com que seja possivel ser chamado sem os parenteses!
    @property
    def preco_final(self):
        return (1-self.desc)*self.preco

# Duas instâncias de produtos!
p1 = Produto('Produto1')
p2 = Produto('Produto2', 6.77)
p3 = Produto('Produto3', 16.77, 0.3)

# print(p3.nome, p3.preco, p3.desc, p3.preco_final())
print(p3.nome, p3.preco, p3.desc, p3.preco_final)

# Encapsulamento: Self.__nome = nome cria um atributo privado. Vantagem: separação por
# getter and setter, podendo adicionar regras úteis, como nunca definir um preço < 0!

# Sobre Herança: Como Reescever métodos!
class Carro:
    def __init__(self):
        self.__velocidade = 0
    def acelerar(self):
        self.__velocidade += 5
        return self.__velocidade
    def frear(self):
        self.__velocidade -= 5
        return self.__velocidade
    @property
    def velocidade(self):
        return self.__velocidade


class Ferrari(Carro):
    def acelerar(self):
        super().acelerar()
        super().acelerar()
        return super().acelerar()

c1 = Carro()
print(c1.acelerar())
print(c1.acelerar())
print(c1.acelerar())
c1 = Ferrari()
print(c1.acelerar())
print(c1.acelerar())
print(c1.acelerar())

# Atributo de classe, método de classe e método estático
class Contador:
    Contador = 0 # Atributo de Classe
    @classmethod # Método de Classe
    def inc(cls):
        cls.Contador += 1
        return cls.Contador
    @classmethod # Método de Classe
    def dec(cls):
        cls.Contador -= 1
        return cls.Contador
    @staticmethod # Quando não preciso acessar nada que pertença a classe
    def main_um(n):
        return n + 1

print(Contador.inc())
print(Contador.dec())
print(Contador.main_um(3))
