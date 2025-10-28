class Estudante:
    escola = "DIO"

    def __init__(self, nome, numero):
        self.nome = nome
        self.numero = numero
        
    def __str__(self):
        return f"{self.nome} ({self.numero}) - {self.escola}"
    
def mostrar_valores(*objs):
    for obj in objs:
        print(obj)

gui = Estudante("Guilherme", 13455)
gi = Estudante("Giovanna", 84736)
print(gui)
print(gi)

mostrar_valores(gui, gi)
gui.numero = 23423
mostrar_valores(gui, gi)