#No.9 Sistema de validación de estudiante para examen final

#Datos del estudiante ingredsados por el sistema
nombre_estudiante = "Maria Renee"
promedio = 78
matricula_pagada = True
activoo = True

#Datos institucionales
estudiante_registrado = nombre_estudiante
registro_oficial = nombre_estudiante #misma referencia
alumnos_autorizados = ["Maria Renee","Carlos Gomez","Ana Ruiz"]

#Validaciones
promedio_valido = promedio >= 75
estado_valido = matricula_pagada and activoo
mismo_registro = estudiante_registrado is registro_oficial
autorizado = nombre_estudiante in alumnos_autorizados

#Resultados
print("Promedio valido ", promedio_valido)
print("Estado de cuenta y activo", estado_valido)
print("Es el mismo rwgistro oficial?", mismo_registro)
print("esta en la lista de autorizados?", autorizado)

#Validacion final combinada
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print("puede presentar el examen final?", puede_presentar_examen)