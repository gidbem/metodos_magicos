class Pessoa:
    def __init__(self, nome, idade, cpf):
        self.__nome = nome
        self.__idade = idade
        self.__cpf = cpf

    #Reescrevendo a função __str__
    #A função __str__ representa a string referente a instancia
    def __str__(self):
        return f'Nome: {self.__nome}, Idade: {self.__idade}, CPF: {self.__cpf}' #posso definir o que irá retornar da maneira que quiser

    #Retorna True se as instancias forem iguais a uma determinada regra
    def __eq__(self, other):
        #Verifica se a instancia comparada é do tipo Pessoa
        if isinstance(other, Pessoa):
            return self.__cpf == other.__cpf
        else:
            return False

    #Retorna o valor determinado com o tamanho da instancia
    def __len__(self):
            return self.__idade

p1 = Pessoa('Juca', 34, 12345)
p2 = Pessoa('Ana', 25, 98765)
p3 = Pessoa('Ana', 25, 98765)

print(p1)
print(p2)

print(p2.__eq__(p3))

print(len(p1))
print(len(p2))



