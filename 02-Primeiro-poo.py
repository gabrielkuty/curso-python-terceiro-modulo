class Bicicleta:
    def __init__(self, cor, modelo, ano, valor, movimento = True, aro = 18):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        self.movimento = movimento
        self.aro = aro
    
    def buzinar(self):
        print("brim (8) brim (8)")
    
    def parar(self):
        self.movimento = False
        print("Bicicleta parada")
    
    def correr(self):
        self.movimento = True
        print("Correndo de bicicleta")
    def trocar_marcha(self, num_marcha):
        print("Marcha ", num_marcha)
        print("Marcha trocada...")
    
    #basico
    #def __str__(self):
    #    return f" Bicicleta: cor = {self.cor}, modelo = {self.modelo}, ano = {self.ano}, valor= {self.valor}"
    
    #avançado
    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"
    

#bicicleta_1 = input("Entre com a cor, modelo, ano e valor da bicicleta: ", Bicicleta())
bicicleta_1 = Bicicleta("preta", "BMX", 2024, "11,999.00")
bicicleta_2 = Bicicleta("Cinza", "VXF", 2024, "13,999.00", False)

bicicleta_1.buzinar()
bicicleta_1.parar()
bicicleta_1.correr()
print("1 ", bicicleta_1.cor, bicicleta_1.modelo, bicicleta_1.valor, "2 ",  bicicleta_2.cor, bicicleta_2.modelo, bicicleta_2.valor)
print(bicicleta_2)
print(bicicleta_1)
bicicleta_2.trocar_marcha(6)