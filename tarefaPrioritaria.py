from tarefa import Tarefa

class TarefaPrioritaria(Tarefa):
    def __init__(self, nome_responsavel, titulo, descricao=None, data_entrega=None, status=None, prioridade=None):
        super().__init__(nome_responsavel, titulo, descricao, data_entrega, status)
        self.__prioridade = prioridade

    @property
    def prioridade(self):
        return self.__prioridade

    @prioridade.setter
    def prioridade(self, value):
        self.__prioridade = value

    def exibir_tarefa(self):
        print(f"[PRIORIDADE {self.__prioridade}] {self.titulo} - {self.status}")
