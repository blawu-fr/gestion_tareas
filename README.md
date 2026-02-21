Documentación de Pruebas Unitarias

🔹 Caso de Uso 1: Crear Tarea

Prueba 1: test_crear_tarea_correctamente
Verifica que:

Se cree una tarea con el título correcto.

El estado inicial sea pendiente.

Se agregue a la lista de tareas.

Prueba 2: test_crear_tarea_con_titulo_vacio
Verifica que:

Se lance un ValueError si el título está vacío.

🔹 Caso de Uso 2: Completar Tarea

Prueba 3: test_completar_tarea_existente
Verifica que:

Una tarea existente cambie su estado a completada.

Prueba 4: test_completar_tarea_inexistente
Verifica que:

Se lance un IndexError si la tarea no existe.