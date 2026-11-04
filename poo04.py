class Estudiante:
    def __init__(self,codigo,nombre, nota):
        self._codigo = codigo
        self.nombre = nombre
        self._nota= nota

    @property
    def codigo(self):
        return self ._codigo
    
    @codigo.setter
    def codigo(self, nuevoCodigo):
        if(nuevoCodigo >=0 ):
            self ._codigo = nuevoCodigo
    @property
    def nombre(self):
        return self ._nombre

    @nombre.setter
    def nombre(self, nuevoNombre):
        if(nuevoNombre != ""):
            self ._nombre = nuevoNombre

    @property
    def nota(self):
        return self ._nota

    @nota.setter
    def nota(self, nuevaNota):
        if(nuevaNota >=0 and nuevaNota <= 5):
            self ._nota= nuevaNota
           

    def mostrar(self):
        return f"{self.codigo} | {self.nombre} | Nota: {self.nota}"

def mostrarTodo(estudiantes):

    print("***LISTADO DE ESTUDIANTES ***")
    for e in estudiantes:
        print(e.mostrar())

def buscarEstudiante(estudiantes,codigoBuscar):

    for e in estudiantes:
        if e.codigo == codigoBuscar:
            return e
    return None

def cambiarNota(estudiantes, codigoBuscar):
   estudiante = buscarEstudiante(estudiantes, codigoBuscar) 
   if estudiante is not None:
       nuevaNota = float(input("Nueva Nota:"))
       if nuevaNota < 0.0 or nuevaNota >5.0:
           return False
       estudiante.nota = nuevaNota
       return True
   return False

estudiantes = []
estudiantes.append(Estudiante(101, "Lucas", 4.7))
estudiantes.append(Estudiante(102, "Mayra", 5.0))
estudiantes.append(Estudiante(103, "Alejandra", 4.2))
estudiantes.append(Estudiante(104, "Salcedo", 4.9))

mostrarTodo(estudiantes)

codigo= int(input("INGRESE EL CODIGO:"))
estudianteBuscado= buscarEstudiante(estudiantes,codigo)
if estudianteBuscado is not None:
    print(f"ENCONTRADO: {estudianteBuscado.mostrar()}")
    if cambiarNota(estudiantes, codigo):
        print("Nota cambiada con exito")
    else:
        print("NOTA INVALIDA")
else:
    print("Codigo no encontrado")


mostrarTodo(estudiantes)

