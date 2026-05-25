#clase padre 1
class camara:
    def __init__(self, megapixeles):
        self.megapixeles = megapixeles
        
#calse padre 2
class reproductor:
    def __init__(self, formato_audio):
        self.formato_audio = formato_audio
        
# clase hija (herencia multiple)
class smartphone(camara, reproductor):
    def __init__(self, marca, megapixeles, formato_audio):
        # inicializando los atributos de las clases padre
        camara.__init__(self, megapixeles)
        reproductor.__init__(self, formato_audio)
        
        # atributo propio de la clase hija
        self.marca = marca
        
    def mostrar_info(self):
        print(f"smartphone: {self.marca}")
        print(f"camara: {self.megapixeles} NP")
        print(f"audio: {self.formato_audio}")
        
#______ probando el codigo ______
mi_telefono = smartphone("Samsung", 50, "flac")
mi_telefono.mostrar_info()

        