#calse padre 1
class volador:
    def volar(self):
        print("Estoy volando por el cielo.")
        
#clase padre 2
class nadador:
    def nadar(self):
        print("Estoy nadando en el agua.")
        
#clase hija que hereda de ambos (herencia multiple)
class pato(volador, nadador):
    def ejecutar_acciones(self):
        self.volar() # heredado de volador
        self.nadar() # heredado de nadador
        
#______ probando el codigo ______
mi_pato = pato()
mi_pato.ejecutar_acciones()
