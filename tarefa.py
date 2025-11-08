from classe_membro import Membro

class Tarefa(Membro):
    tarefas = {} 

    def __init__(self, nome_responsavel, titulo, descricao=None, data_entrega=None, status=None):
        super().__init__()  
        self.nome = nome_responsavel
        self.__titulo = titulo
        self.__descricao = descricao
        self.__data_entrega = data_entrega
        self.__status = status
        Tarefa.tarefas[titulo] = self 

    @property
    def titulo(self):
        return self.__titulo

    @titulo.setter
    def titulo(self, value):
        self.__titulo = value

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, value):
        self.__descricao = value

    @property
    def data_entrega(self):
        return self.__data_entrega

    @data_entrega.setter
    def data_entrega(self, value):
        self.__data_entrega = value

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value

    def alterar_status(self, titulo_tarefa, novo_status):
        if titulo_tarefa in Tarefa.tarefas:
            tarefa = Tarefa.tarefas[titulo_tarefa]
            tarefa.status = novo_status
            print(f"Status da tarefa '{titulo_tarefa}' alterado para '{novo_status}'.")
        else:
            print(f"Tarefa '{titulo_tarefa}' não encontrada.")

    def exibir_infor(self):
        print(f"{self.__titulo} - {self.__status}")

    def gerar_relatorio(self, tarefas_dict):
        total = len(tarefas_dict)
        pendentes = 0
        andamento = 0
        concluidas = 0

        for tarefa in tarefas_dict.values():
            status = tarefa.status.lower() if tarefa.status else "pendente" 
            if status == "pendente":
                pendentes += 1
            elif status == "em andamento":
                andamento += 1
            elif status == "concluída":
                concluidas += 1

        print("\n RELATÓRIO DE PROGRESSO")
        print("-" * 30)
        print(f"Total de tarefas: {total}")
        print(f"Tarefas pendentes: {pendentes}")
        print(f"Tarefas em andamento: {andamento}")
        print(f"Tarefas concluídas: {concluidas}")

