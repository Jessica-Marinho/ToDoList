# PROJETO TO DO LIST

tarefas = [] # lista para guardar as tarefas

while True: # mantém o menu repetindo em loop          
    print("\nMENU")  #\n serve para quebrar linhas
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Marcar como concluída")
    print("4 - Remover tarefa")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":  # adiciona a nova tarefa
        nome = input("Adicionar tarefa: ")
        tarefas = tarefas + [nome]   
        print("Tarefa adicionada.")

    elif opcao == "2": # lista tarefas
        if tarefas == []:
            print("Nenhuma tarefa.")
        else:
            print("\nLISTA DE TAREFAS")
            for i, nome in enumerate(tarefas, start=1):
                print(f"{i}. {nome}")

    elif opcao == "3":  # marca como concluída alguma tarefa
        if tarefas == []:
            print("Nenhuma tarefa.")
        else:
            for i, nome in enumerate(tarefas, start=1):
                print(f"{i}. {nome}")
            numero = int(input("Número da tarefa a concluir: "))
            tarefas[numero-1] = tarefas[numero-1] + " - Concluída"
            print("Tarefa concluída.")

    elif opcao == "4":  # remove tarefas
        if tarefas == []:
            print("Nenhuma tarefa.")
        else:
            for i, nome in enumerate(tarefas, start=1):
                print(f"{i}. {nome}")
            numero = int(input("Número da tarefa para remover: "))
            nova_lista = []
            for i, nome in enumerate(tarefas, start=1):
                if i != numero:
                    nova_lista = nova_lista + [nome]
            tarefas = nova_lista
            print("A tarefa foi removida com sucesso")

    elif opcao == "5":  # comando de sair 
        print("Saindo do programa. Até logo!")
        break

    else:
        print("Opção inválida.")