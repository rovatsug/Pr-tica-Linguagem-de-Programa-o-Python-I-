#!python3

# Organizador de Tarefas

global contador_id
contador_id = 2

tarefas = [
    {'id': 1, 'titulo': 'Estudar comprehensions', 'feita': False, 'horas': 1.5, 'ativo': True},
    {'id': 2, 'titulo': 'Revisar CLI', 'feita': True, 'horas': 1.0, 'ativo': True},
]

def recebe_comando():
    comandos_permitidos = ['add', 'list', 'done', 'delete', 'out']
    print(f'Digite um dos comandos: ')
    print(' - '.join(comandos_permitidos))
    comando = str(input('Digite um comando: ').lower())
    if comando not in comandos_permitidos:
        comando = 'out'
        print('Comando inválido!')
    return comando

def listagem():
    for tarefa in tarefas:
        if tarefa['ativo'] == False:
            continue
        if tarefa['feita'] == True:
            print(f'[X] #{tarefa['id']} - {tarefa['titulo']} << {tarefa['horas']} horas >>')
        else:
            print(f'[ ] #{tarefa['id']} - {tarefa['titulo']} << {tarefa['horas']} horas >>')
    temp = input()

def conclusao():
    comando = str(input('Gostaria de listar as tarefas para relembrar os identificadores? y/n: ').lower())
    if comando == 'y':
        listagem()
    elif comando == 'n':
        pass
    else:
        print('Comando inválido!')
        return
    identif = int(input('Insira o identificador da tarefa concluida: '))
    
    for tarefa in tarefas:
        if tarefa['id'] == identif:
            tarefa['feita'] = True
            print('Tarefa marcada como concluída!')
            return

    print('Tarefa não encontrada.')

def excluir():
    comando = str(input('Gostaria de listar as tarefas para relembrar os identificadores? y/n: ').lower())
    if comando == 'y':
        listagem()
    elif comando == 'n':
        pass
    else:
        print('Comando inválido!')
        return
    identif = int(input('Insira o identificador da tarefa que será deletada: '))
    temp = str(input('Você gostaria de desistir da etapa atual? Ela é irreversível! Continuar? y/n: ').lower())
    if temp == 'y':
        pass
    elif comando == 'n':
        return
    else:
        print('Comando inválido!')
        return

    
    for tarefa in tarefas:
        if tarefa['id'] == identif:
            tarefa['ativo'] = False
            print('Tarefa excluída!')
            return

    print('Tarefa não encontrada.')

def adicionar():
    global contador_id
    titulo = str(input('Insira o título da sua tarefa: '))
    tempo = str(input('Informe o tempo de duração em horas (*default=2.0h): '))

    try:
        tempo2 = float(tempo)
    except:
        tempo2 = 2.0

    contador_id += 1

    tarefas.append({
        'id': contador_id,
        'titulo': titulo,
        'horas': tempo2,
        'feita': False,
        'ativo': True,
    })
    print('Tarefa adicionada com identificador ' + str(contador_id))
    


def main():
    comando = recebe_comando()
    while comando != 'out':
        if comando == 'add':
            adicionar()
        elif comando == 'list':
            listagem()
        elif comando == 'done':
            conclusao()
        elif comando == 'delete':
            excluir()
        else:
            break
        comando = recebe_comando()

main()
