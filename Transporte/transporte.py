from Transporte.rutas import Rutas
from Transporte.horario import Horario

class Transporte(Rutas, Horario):

    def __init__(self, tipo="", codigo_r="", origen="", destino="", paradas_i="", codigo_h="", dia="", hora_salida=""):
        super().__init__(codigo_r, origen, destino, paradas_i)
        super().__init__(codigo_h, dia, hora_salida)
        self.__tipo = tipo

    def __str__(self):
        return f"Tipo de transporte :{self.__tipo} \n Rutas :{self.getcodigo_r()} {self.getorigen()} {self.getdestino()} {self.getparadas_i()} \n Horario :{self.getdia} {self.gethorario_salida}"

    def gettipo(self):
        return self.__tipo
    
    def settipo(self, tipo):
        self.__tipo = tipo

        
    