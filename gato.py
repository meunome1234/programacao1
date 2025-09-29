#classe gato 1
class Gato:
    def __init__(self, nome, som):
        self.nome = nome
        self.som = som
        self.melhor_amigo = None #melhor amigo (vazio) 4

#objetos da classe gato 2
gato1 = Gato("farofa", "Miau",)

gato2 = Gato("nino", "weon")

gato3 = Gato("gringo", "miun")


#--------print("nome e miadodos gatos") 3
print(f"{gato1.nome} {gato1.som}")#nome e som gato1


print(f"{gato2.nome} {gato2.som}")#nome e som gato2


print(f"{gato3.nome} {gato3.som}")#nome e som gato3


#atributo melhor amigo (vazio) 4



#definição melhor amigo 5
gato1.melhor_amigo = gato2
gato2.melhor_amigo = gato1


#impressão melhor amigo 6
print(f" o gato 1 se chama {gato1.nome}, o miado dele é {gato1.som}. O melhor amigo do {gato1.nome} é o {gato1.melhor_amigo.nome}")
print(f" o gato 2 se chama {gato2.nome}, o miado dele é {gato2.som}. O melhor amigo do {gato2.nome} é o {gato2.melhor_amigo.nome}")