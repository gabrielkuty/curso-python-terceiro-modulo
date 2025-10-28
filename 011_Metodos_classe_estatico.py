class Pessoa:
    def __init__(self, nome = None, idade = None):
        self.nome = nome
        self.idade = idade
    
    @classmethod
    def criar_apartir_data_nascimento(cls, ano, mes, dia, nome):
        idade = 2022 - ano
        return cls(nome, idade)
    
    @staticmethod
    def e_maior_idade(idade):
        return idade >= 18

#p = Pessoa("Guilherme", 18)
#print(p.nome, p.idade)

p_2 = Pessoa.criar_apartir_data_nascimento(1994, 3, 21, "Guilherme")

print(p_2.nome, p_2.idade)
print(Pessoa.e_maior_idade(17))
print(Pessoa.e_maior_idade(28))