class Tarea:
    def __init__(self, titulo):
        if not titulo:
            raise ValueError("El título no puede estar vacío")
        self.titulo = titulo
        self.completada = False


class GestorTareas:
    def __init__(self):
        self.tareas = []

    def crear_tarea(self, titulo):
        tarea = Tarea(titulo)
        self.tareas.append(tarea)
        return tarea

    def completar_tarea(self, indice):
        if indice < 0 or indice >= len(self.tareas):
            raise IndexError("La tarea no existe")
        self.tareas[indice].completada = True
        return self.tareas[indice]