class Registro:
    # Esta clase sirve para mostrar cómo funcionan
    # el constructor y el destructor en Python

    def __init__(self, archivo):
        # Constructor: se ejecuta cuando se crea el objeto
        # Aquí se inicializan los atributos
        self.archivo = open(archivo, "w")
        self.archivo.write("Inicio del registro\n")
        print("Se creó el objeto y se abrió el archivo")

    def escribir(self, texto):
        # Método para escribir texto en el archivo
        self.archivo.write(texto + "\n")

    def __del__(self):
        # Destructor: se ejecuta cuando el objeto se elimina
        # o cuando termina el programa
        self.archivo.close()
        print("Se cerró el archivo y se destruyó el objeto")


# Programa principal
registro = Registro("datos.txt")
registro.escribir("Primera línea de información")
registro.escribir("Segunda línea de información")

# Al finalizar el programa, Python ejecuta el destructor automáticamente
