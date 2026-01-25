from classe_membro import Membro
from tarefa import Tarefa
from tarefaPrioritaria import TarefaPrioritaria
from database import conectar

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

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM membros WHERE nome = %s", (nome,))
        if cursor.fetchone():
            print("Membro já cadastrado.")
            cursor.close()
            conn.close()
            continue

        cursor.execute(
            "INSERT INTO membros (nome, cargo) VALUES (%s, %s)",
            (nome, cargo)
        )

        conn.commit()
        cursor.close()
        conn.close()

        print("Membro cadastrado com sucesso.")

    elif escolha == 2:
        print("TIPO DE TAREFA:")
        print("[1] NORMAL")
        print("[2] PRIORITÁRIA")

        try:
            tipo = int(input("Escolha: "))
            if tipo not in [1, 2]:
                raise ValueError
        except ValueError:
            print("Escolha inválida!")
            continue

        titulo = input("Título da tarefa: ").strip()
        descricao = input("Descrição: ").strip()
        data_entrega = input("Data de entrega (dd/mm/yyyy): ").strip()

        if not titulo:
            print("Título inválido!")
            continue

        print("STATUS:")
        print("[1] PENDENTE")
        print("[2] EM ANDAMENTO")
        print("[3] CONCLUÍDA")

        try:
            s = int(input())
            status = {1: "pendente", 2: "em andamento", 3: "concluída"}[s]
        except:
            status = "pendente"

        nome_membro = input("Nome do responsável: ").strip()

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM membros WHERE nome = %s", (nome_membro,))
        resultado = cursor.fetchone()

        if not resultado:
            print("Membro não encontrado.")
            cursor.close()
            conn.close()
            continue

        membro_id = resultado[0]

        prioridade = None
        if tipo == 2:
            prioridade = input("Prioridade (alta, média, baixa): ").strip() or "média"

        cursor.execute("""
            INSERT INTO tarefas
            (titulo, descricao, data_entrega, status, membro_id, prioridade)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            titulo,
            descricao,
            data_entrega,
            status,
            membro_id,
            prioridade
        ))

        conn.commit()
        cursor.close()
        conn.close()

        print("Tarefa cadastrada com sucesso.")

    elif escolha == 3:
        titulo = input("Título da tarefa: ").strip()

        print("NOVO STATUS:")
        print("[1] PENDENTE")
        print("[2] EM ANDAMENTO")
        print("[3] CONCLUÍDA")

        try:
            s = int(input())
            novo_status = {1: "pendente", 2: "em andamento", 3: "concluída"}[s]
        except:
            print("Status inválido.")
            continue

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE tarefas SET status = %s WHERE titulo = %s",
            (novo_status, titulo)
        )

        if cursor.rowcount == 0:
            print("Tarefa não encontrada.")
        else:
            conn.commit()
            print("Status atualizado com sucesso.")

        cursor.close()
        conn.close()

    elif escolha == 4:
        nome = input("Nome do membro: ").strip()

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT t.titulo, t.status, t.prioridade
            FROM tarefas t
            JOIN membros m ON t.membro_id = m.id
            WHERE m.nome = %s
        """, (nome,))

        tarefas = cursor.fetchall()

        if not tarefas:
            print("Nenhuma tarefa encontrada.")
        else:
            print(f"\nTarefas de {nome}:")
            for t in tarefas:
                if t[2]:
                    print(f" - {t[0]} [{t[1]}] (prioridade: {t[2]})")
                else:
                    print(f" - {t[0]} [{t[1]}]")

        cursor.close()
        conn.close()

    elif escolha == 5:
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT 
                COUNT(*),
                SUM(status = 'pendente'),
                SUM(status = 'em andamento'),
                SUM(status = 'concluída')
            FROM tarefas
        """)

        total, pendentes, andamento, concluidas = cursor.fetchone()

        print("\nRELATÓRIO DE PROGRESSO")
        print("-" * 30)
        print(f"Total de tarefas: {total}")
        print(f"Pendentes: {pendentes or 0}")
        print(f"Em andamento: {andamento or 0}")
        print(f"Concluídas: {concluidas or 0}")

        cursor.close()
        conn.close()

    elif escolha == 0:
        print("Saindo do sistema.")
        break

    else:
        print("Opção inválida.")
