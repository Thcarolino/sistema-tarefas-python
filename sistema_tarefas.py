"""
Sistema de Gestão de Tarefas

Funcionalidades:
1. Adicionar tarefa
2. Listar tarefas
3. Marcar tarefa como concluída
4. Remover tarefa
5. Sair
"""

tarefas = []


def adicionar_tarefa(lista, descricao, status="Pendente"):
    """
    Adiciona uma nova tarefa à lista.

    Parâmetros:
    lista: lista onde a tarefa será armazenada.
    descricao: descrição da tarefa.
    status: status inicial da tarefa.

    Retorno:
    Retorna a lista atualizada.
    """
    tarefa = {
        "id": len(lista) + 1,
        "descricao": descricao,
        "status": status
    }

    lista.append(tarefa)
    return lista


def listar_tarefas(lista):
    """
    Lista todas as tarefas cadastradas.

    Parâmetros:
    lista: lista de tarefas.

    Retorno:
    Não retorna valor, apenas imprime as tarefas.
    """
    if len(lista) == 0:
        print("\nNenhuma tarefa cadastrada.")
    else:
        print("\nLista de Tarefas:")
        for tarefa in lista:
            print(f"{tarefa['id']} - {tarefa['descricao']} | Status: {tarefa['status']}")


def marcar_concluida(lista, id_tarefa):
    """
    Marca uma tarefa como concluída.

    Parâmetros:
    lista: lista de tarefas.
    id_tarefa: ID da tarefa que será concluída.

    Retorno:
    Retorna True se encontrou a tarefa, False caso contrário.
    """
    for tarefa in lista:
        if tarefa["id"] == id_tarefa:
            tarefa["status"] = "Concluída"
            return True

    return False


def remover_tarefa(lista, id_tarefa):
    """
    Remove uma tarefa da lista.

    Parâmetros:
    lista: lista de tarefas.
    id_tarefa: ID da tarefa que será removida.

    Retorno:
    Retorna True se removeu a tarefa, False caso contrário.
    """
    for tarefa in lista:
        if tarefa["id"] == id_tarefa:
            lista.remove(tarefa)
            return True

    return False


def menu():
    """
    Exibe o menu principal do sistema.

    Parâmetros:
    Nenhum.

    Retorno:
    Não retorna valor.
    """
    while True:
        print("\n===== SISTEMA DE GESTÃO DE TAREFAS =====")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Marcar tarefa como concluída")
        print("4 - Remover tarefa")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            descricao = input("Digite a descrição da tarefa: ")
            adicionar_tarefa(tarefas, descricao)
            print("Tarefa adicionada com sucesso!")

        elif opcao == "2":
            listar_tarefas(tarefas)

        elif opcao == "3":
            listar_tarefas(tarefas)
            id_tarefa = int(input("Digite o ID da tarefa concluída: "))

            if marcar_concluida(tarefas, id_tarefa):
                print("Tarefa marcada como concluída!")
            else:
                print("Tarefa não encontrada.")

        elif opcao == "4":
            listar_tarefas(tarefas)
            id_tarefa = int(input("Digite o ID da tarefa que deseja remover: "))

            if remover_tarefa(tarefas, id_tarefa):
                print("Tarefa removida com sucesso!")
            else:
                print("Tarefa não encontrada.")

        elif opcao == "5":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida. Tente novamente.")


menu()