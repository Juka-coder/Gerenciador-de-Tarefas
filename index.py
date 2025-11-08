from classe_membro import Membro
from tarefa import Tarefa
from tarefaPrioritaria import TarefaPrioritaria

membros = {}
tarefas = {}

while True:
    print("\n" + "=" * 35)
    print(" SISTEMA DE GESTÃO DE PROJETOS E EQUIPE")
    print("=" * 35)
    print("[1] Cadastrar Membro")
    print("[2] Cadastrar Tarefa")
    print("[3] Alterar Status de Tarefa")
    print("[4] Listar Tarefas por Membro")
    print("[5] Gerar Relatório")
    print("[0] Sair")
    print("-" * 35)

    try:
        escolha = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite um número válido!")
        continue

    if escolha == 1:
        nome = input("Nome: ").strip()
        cargo = input("Cargo: ").strip()

        if not nome:
            print("Nome inválido!")
            continue

        if nome in membros:
            print("Membro já cadastrado.")
            continue

        m = Membro()
        m.nome = nome
        m.cargo = cargo
        m.cadastro_membros()
        membros[nome] = m

    elif escolha == 2:
        print("TIPO DE TAREFA: \n[1] NORMAL \n[2] PRIORITÁRIA")
        try:
            escolha2 = int(input("Escolha uma opção: "))
            if escolha2 not in [1, 2]:
                raise ValueError
        except ValueError:
            print("Escolha inválida!")
            continue

        titulo = input("Título da tarefa: ").strip()
        descricao = input("Descrição da tarefa: ").strip()
        data_entrega = input("Data de entrega [dd/mm/yyyy]: ").strip()

        if not titulo:
            print("Título inválido!")
            continue

        print("STATUS DA TAREFA: \n[1] PENDENTE \n[2] EM ANDAMENTO \n[3] CONCLUÍDA")
        try:
            escolha3 = int(input())
            if escolha3 == 1:
                status = "pendente"
            elif escolha3 == 2:
                status = "em andamento"
            elif escolha3 == 3:
                status = "concluída"
            else:
                raise ValueError
        except ValueError:
            print("Status inválido! Definindo como pendente.")
            status = "pendente"

        nome_responsavel = input("Nome do responsável pela tarefa: ").strip()
        if nome_responsavel not in membros:
            print("Membro não encontrado. Cadastre o membro primeiro.")
            continue

        if escolha2 == 1:
            tarefa_inst = Tarefa(nome_responsavel, titulo, descricao, data_entrega, status)
        else:
            prioridade = input("Prioridade (ex: alta, média, baixa): ").strip()
            if not prioridade:
                prioridade = "média"
            tarefa_inst = TarefaPrioritaria(nome_responsavel, titulo, descricao, data_entrega, status, prioridade)
            tarefa_inst.prioridade = prioridade

        membros[nome_responsavel].tarefa[titulo] = tarefa_inst
        tarefas[titulo] = tarefa_inst
        print(f"Tarefa '{titulo}' atribuída a {nome_responsavel}.")

    elif escolha == 3:
        titulo = input("Título da tarefa: ").strip()
        if titulo not in tarefas:
            print("Tarefa não encontrada.")
            continue

        print("STATUS DA TAREFA: \n[1] PENDENTE \n[2] EM ANDAMENTO \n[3] CONCLUÍDA")
        try:
            escolha4 = int(input())
            if escolha4 == 1:
                status = "pendente"
            elif escolha4 == 2:
                status = "em andamento"
            elif escolha4 == 3:
                status = "concluída"
            else:
                raise ValueError
        except ValueError:
            print("Status inválido! Mantendo o atual.")
            status = tarefas[titulo].status or "pendente"

        tarefas[titulo].alterar_status(titulo, status)

    elif escolha == 4:
        nome_usuario = input("Nome do membro: ").strip()
        if nome_usuario in membros:
            membros[nome_usuario].listar_tarefas(nome_usuario)
        else:
            print("Membro não encontrado.")

    elif escolha == 5:
        temp = Tarefa("temp", "temp")
        temp.gerar_relatorio(Tarefa.tarefas)

    elif escolha == 0:
        print("\nSaindo do sistema. Até logo!")
        break

    else:
        print("\nOpção inválida. Por favor, escolha uma opção válida.")

