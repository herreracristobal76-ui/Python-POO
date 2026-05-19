from Transporte.rutas import Rutas
from Transporte.horario import Horario

class Transporte(Rutas, Horario):

    def __init__(self, tipo="", rutas=[], horarios=[]):
        self.__tipo = tipo
        self.__rutas = rutas
        self.__horarios = horarios
        

    def __str__(self):
        rutas_str = ", ".join([r.getcodigo_r() for r in self.__rutas])
        horarios_str = ", ".join([f"{h.getdia()} {h.gethorario_salida()}" for h in self.__horarios])
        return f"Transporte: {self.__tipo} \nRutas: {rutas_str} \nHorario: {horarios_str}"

    def gettipo(self):
        return self.__tipo
    
    def getrutas(self):
        return self.__rutas
    
    def gethorarios(self):
        return self.__horarios
    
    def settipo(self, tipo):
        self.__tipo = tipo

    def setrutas(self, rutas):
        self.__rutas = rutas

    def sethorarios(self, horarios):
        self.__horarios = horarios

        
    