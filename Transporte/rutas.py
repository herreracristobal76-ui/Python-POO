class Rutas:

    def __init__(self, codigo_r="",origen="",destino="",paradas_i=""):
        self.__codigo_r = codigo_r
        self.__origen = origen
        self.__destino = destino
        self.__paradas_i = paradas_i

    def getcodigo_r(self):
        return self.__codigo_r
    
    def getorigen(self):
        return self.__origen
    
    def getdestino(self):
        return self.__destino
    
    def getparadas_i(self):
        return self.__paradas_i
    
    def setcodigo_r(self, codigo_r):
        self.__codigo_r = codigo_r

    def setorigen(self, origen):
        self.__origen = origen
    
    def setdestino(self, destino):
        self.__destino = destino
    
    def setparadas_i(self, paradas_i):
        self.__paradas_i = paradas_i
        