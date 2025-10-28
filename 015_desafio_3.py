"""Descrição
Implemente uma classe ConversorTemperatura que converte temperaturas
de Celsius para Fahrenheit. A classe deve incluir um método chamado
celsius_para_fahrenheit que realiza o cálculo de conversão.
A fórmula para converter de Celsius para Fahrenheit é:

Fahrenheit=(Celsius×95)+32Fahrenheit=(Celsius×59​)+32
formula usada (self.celsius * 1.8) + 32

Você também deverá criar uma instância do conversor e utilizar
essa instância para realizar a conversão.
"""
#TODO: Crie uma classe para converter temperaturas de Celsius para Fahrenheit e um método que realiza o cálculo de conversão:
class ConversorTemperatura:
    def __init__(self, celsius):
        self.celsius = celsius
      
    def celsius_para_fahrenheit(self):
        return (self.celsius * 1.8) + 32

# Entrada do usuário
celsius = float(input())

# TODO: Crie uma instância do conversor:
conversor = ConversorTemperatura(celsius)

fahrenheit = conversor.celsius_para_fahrenheit()
print(fahrenheit)