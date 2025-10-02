class Mascota:
    def __init__(self,nombre, tipo, edad):
        self.nombre = nombre
        self.tipo = tipo
        self.edad = edad
    
    def presentar(self):
        print(f"hola soy un {self.tipo} que habla, me llamo {self.nombre} y tengo {self.edad} años")

class Veterinaria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.mascotas = []

    def agregar_mascota(self,mascota):
        self.mascotas.append(mascota)
        print(f"se pudo agregar a {mascota.nombre}")

    def mostrar_mascotas(self):
        for i in self.mascotas:
            print("-----------------------")
            print(f"nombre: {i.nombre}")
            print(f"tipo: {i.tipo}")
            print(f"edad: {i.edad}")

m1 = Mascota("Pancho","perro",4)
m2 = Mascota("Rigby","gato",3)

v1 = Veterinaria("papu")

m1.presentar()
m2.presentar()

v1.agregar_mascota(m1)
v1.agregar_mascota(m2)

v1.mostrar_mascotas()