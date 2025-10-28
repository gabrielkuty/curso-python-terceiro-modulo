"""Descrição
O desafio consiste em implementar uma classe Calculadora que 
utilize os princípios da Programação Orientada a Objetos (POO).
A classe deve conter um método para realizar a operação de soma
entre dois números inteiros, encapsulando assim a lógica matemática
da adição."""
# TODO: Crie uma classe e método para realizar a soma:
class Calculadora:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        
    #def soma(self, num1, num2):
    def soma(self):
        return self.num1 + self.num2
    
num1 = int(input())
num2 = int(input())

# Criando uma instância da calculadora
calc = Calculadora(num1, num2)

resultado = calc.soma()
print(resultado)