from database import conectar

class Membro:

    def __init__(self, nome, cargo):
        self.__nome = nome
        self.__cargo = cargo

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
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO membros (nome, cargo) VALUES (%s, %s)",
            (self.__nome, self.__cargo)
        )

        conn.commit()
        cursor.close()
        conn.close()

        print("Membro cadastrado com sucesso")

    def listar_tarefas(self, nome_usuario):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT t.titulo, t.status
            FROM tarefas t
            JOIN membros m ON t.membro_id = m.id
            WHERE m.nome = %s
        """, (nome_usuario,))

        tarefas = cursor.fetchall()

        print(f"\nTarefas de {nome_usuario}:")
        for t in tarefas:
            print(f" - {t[0]} [{t[1]}]")

        cursor.close()
        conn.close()
