class Membro:
    membros = {}  
    
    def __init__(self):
        self.__nome = None
        self.__cargo = None
        self.tarefa = {} 

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, value):
        self.__nome = value

    @property
    def cargo(self):
        return self.__cargo

    @cargo.setter
    def cargo(self, value):
        self.__cargo = value

    def cadastro_membros(self):
        if self.__nome in Membro.membros:
            print("Membro já cadastrado")
        else:
            Membro.membros[self.__nome] = self
            print("Membro cadastrado com sucesso")

    def listar_tarefas(self, nome_usuario):
        if self.__nome.lower() == nome_usuario.lower():
            print(f"\nTarefas de {self.__nome}:")
            for t in self.tarefa.values():
                print(f" - {t.titulo} [{t.status}]")
        else:
            print(f"O nome '{nome_usuario}' não corresponde a este membro.")
