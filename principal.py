from Transporte.transporte import Transporte
from Transporte.horario import Horario
from Transporte.rutas import Rutas



if __name__ == "__main__":
     R1 = Rutas("R1", "Centro", "UCM", "[Centro, Hospital, UCM]")
     R2 = Rutas("R2", "Terminal", "Mall", "[Terminal, Mall]")
     R3 = Rutas("R3", "Centro", "Estadio", "[Centro, Estadio]")
     R4 = Rutas("R4", "Sur", " Universidad", "[Sur, Universidad]")
     R5 = Rutas("R5", "Norte", "Universidad", "[Norte, Universidad]")
     R6 = Rutas("R6", "Centro", " Norte", "[Centro, Norte]")
     R7 = Rutas("R7", "Centro", " Universidad", "[Centro, Universidad]")

     todas_rutas = [R1, R2, R3, R4, R5, R6, R7]

     H1 = Horario("H1", "Lunes", "08:00")
     H2 = Horario("H2", "Lunes", "12:00")
     H3 = Horario("H3", "Martes", "09:00")
     H4 = Horario("H4", "Martes", "13:00")
     H5 = Horario("H5", "Lunes", "07:30")
     H6 = Horario("H6", "Lunes", "11:30")
     H7 = Horario("H7", "Lunes", "18:00")

     bus1   = Transporte("Bus",   [R1, R2, R3], [H1, H2])
     bus2   = Transporte("Bus",   [R4, R5], [H3, H4])
     metro1 = Transporte("Metro", [R6, R7], [H5, H6, H7])

     transportes = [bus1, bus2, metro1]

     for t in transportes:
          print(t,"\n")
     
     total_vaiajes = sum(len(t.getrutas()) * len(t.gethorarios()) for t in transportes)
     print(f"Total de viajes posibles: {total_vaiajes}")

     print(f"Transportes disponibles: {len(transportes)}")

     rutas_filtradas = set(r.getcodigo_r() for r in todas_rutas if "Centro" in r.getparadas_i() or "Universidad" in r.getparadas_i())
     print(f"Rutas por Centro o Universidad: {len(rutas_filtradas)} -> {rutas_filtradas}")

     
     
