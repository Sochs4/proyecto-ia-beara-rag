# Reglas de negocio del sistema Beara

El campo EmpleadoId es utilizado como identificador para relacionar empleados con usuarios y pagos.

Si el campo EmpleadoId cambia de nombre, tipo de dato o se elimina, se verían afectados los siguientes componentes:

- La entidad Empleado.cs
- La entidad Usuario.cs
- La entidad Pago.cs
- El diccionario de datos
- Las consultas de trazabilidad
- La relación entre empleados, usuarios y pagos

Impacto esperado:
- Los usuarios podrían quedar sin relación con su empleado.
- Los pagos podrían no asociarse correctamente.
- La trazabilidad entre Excel y código dejaría de coincidir.
- El sistema podría devolver respuestas incompletas o incorrectas.

Recomendación:
Antes de cambiar EmpleadoId, se debe actualizar el diccionario de datos, revisar todas las entidades de código y volver a indexar la base vectorial.