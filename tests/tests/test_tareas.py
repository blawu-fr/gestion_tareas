import pytest
from app.tareas import GestorTareas, Tarea

# ---------------------------
# PRUEBAS CASO DE USO 1
# Crear Tarea
# ---------------------------

def test_crear_tarea_correctamente():
    gestor = GestorTareas()
    tarea = gestor.crear_tarea("Estudiar pruebas unitarias")

    assert tarea.titulo == "Estudiar pruebas unitarias"
    assert tarea.completada is False
    assert len(gestor.tareas) == 1


def test_crear_tarea_con_titulo_vacio():
    gestor = GestorTareas()

    with pytest.raises(ValueError):
        gestor.crear_tarea("")


# ---------------------------
# PRUEBAS CASO DE USO 2
# Completar Tarea
# ---------------------------

def test_completar_tarea_existente():
    gestor = GestorTareas()
    gestor.crear_tarea("Hacer ejercicio")

    tarea = gestor.completar_tarea(0)

    assert tarea.completada is True


def test_completar_tarea_inexistente():
    gestor = GestorTareas()

    with pytest.raises(IndexError):
        gestor.completar_tarea(0)