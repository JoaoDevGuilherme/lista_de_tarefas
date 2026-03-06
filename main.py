lista_de_tarefas = []
PRIORIDADES = ("baixa","media","alta")
STATUS_VALIDOS = {"PENDENTE", "CONCLUIDA"}

while True:
    print("\n--- Lista de Tarefas ---")
    print("1. Adicionar Tarefas")
    print("2. Visualizar Tarefas")
    print("3. Concluir Tarefa")
    print("4. Remover Tarefa")
    print("5. Sair.")

    opcao = input("Escolha uma opção: ")

    if opcao == "5":
       print("Saindo do sistema")
       break

    elif opcao =="1":
        titulo = input("Titulo da tarefa: ")

        while True:
            prioridade = input(f"Prioridade {PRIORIDADES}: ").lower()
            if prioridade in PRIORIDADES:
                break
            else: 
                print("Prioridade inválida!")
        
        nova_tarefa ={
            "titulo": titulo,
            "prioridade": prioridade,
            "status": "pendente"
        }
        lista_de_tarefas.append(nova_tarefa)
        print(f"Tarefa '{titulo}' adicionada!")

    elif opcao == "2":
        if not lista_de_tarefas:
          print("\nA lista está vazia")
        else:
            print("\nLista atual:")
            for i, tarefa in enumerate(lista_de_tarefas):
                print(f"{i} | {tarefa['titulo']} ({tarefa['prioridade']}) - [{tarefa['status']}]")

    elif opcao == "3":
        if not lista_de_tarefas:
            print("Lista vazia")

        else:
            idx = int(input("Indice da tarefa para concluir: "))
            if 0<=idx < len(lista_de_tarefas):
                lista_de_tarefas[idx]["status"] = "concluida"
                print("Status Atualizado")
            else:
                print("Indice inválido")

    elif opcao == "4":
        if not lista_de_tarefas:
            print("Lista vazia")
        else:
            idx = int(input("Indice da tarefa para remover: "))
            if 0<=idx < len(lista_de_tarefas):
                removida = lista_de_tarefas.pop(idx)
            
                print(f"Tarefa '{removida['titulo']}' removida!")
            else:
                print("Indice inválido!")
    
    else:
        print("Opção Inválida, tente de 1 a 5.") 