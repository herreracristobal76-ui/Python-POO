class Horario:

    def __init__(self, codigo_h="", dia="", hora_salida=""):
        self.__codigo_h = codigo_h
        self.__dia = dia
        self.__hora_salida = hora_salida

    def getcodigo_h(self):
        return self.__codigo_h
    
    def getdia(self):
        return self.__dia
    
    def gethorario_salida(self):
        return self.__hora_salida
    
    def setcodigo_h(self, codigo_h):
        self.__codigo_h = codigo_h

    def setdia(self, dia):
        self.__dia = dia

    def sethora_salida(self, hora_salida):
        self.__hora_salida = hora_salida

