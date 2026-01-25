from database import conectar

class Tarefa:

    def __init__(self, membro_id, titulo, descricao=None, data_entrega=None, status="pendente"):
        self.__membro_id = membro_id
        self.__titulo = titulo
        self.__descricao = descricao
        self.__data_entrega = data_entrega
        self.__status = status

    @property
    def titulo(self):
        return self.__titulo

    @property
    def descricao(self):
        return self.__descricao

    @property
    def data_entrega(self):
        return self.__data_entrega

    @property
    def status(self):
        return self.__status

    def alterar_status(self, novo_status):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE tarefas SET status = %s WHERE titulo = %s",
            (novo_status, self.__titulo)
        )

        conn.commit()
        cursor.close()
        conn.close()

        self.__status = novo_status

    def exibir_info(self):
        print(f"{self.__titulo} - {self.__status}")

    def gerar_relatorio(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT 
                COUNT(*) AS total,
                SUM(status = 'pendente') AS pendentes,
                SUM(status = 'em andamento') AS andamento,
                SUM(status = 'concluída') AS concluidas
            FROM tarefas
        """)

        total, pendentes, andamento, concluidas = cursor.fetchone()

        pendentes = pendentes or 0
        andamento = andamento or 0
        concluidas = concluidas or 0

        print("\n RELATÓRIO DE PROGRESSO")
        print("-" * 30)
        print(f"Total de tarefas: {total}")
        print(f"Tarefas pendentes: {pendentes}")
        print(f"Tarefas em andamento: {andamento}")
        print(f"Tarefas concluídas: {concluidas}")

        cursor.close()
        conn.close()
