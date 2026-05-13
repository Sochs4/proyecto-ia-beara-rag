# Trazabilidad del Sistema Bancario Digital

## ClienteId

El campo ClienteId se utiliza para relacionar clientes con cuentas bancarias.

Archivos relacionados:

- Cliente.cs
- CuentaBancaria.cs
- ClienteService.cs
- CuentaService.cs

## CuentaId

El campo CuentaId identifica una cuenta bancaria.

Archivos relacionados:

- CuentaBancaria.cs
- Transferencia.cs
- Movimiento.cs
- TransferenciaService.cs

## TransferenciaId

El campo TransferenciaId identifica una transferencia bancaria.

Archivos relacionados:

- Transferencia.cs
- Movimiento.cs
- Auditoria.cs
- Notificacion.cs

## UsuarioId

El campo UsuarioId identifica al usuario que realiza operaciones críticas.

Archivos relacionados:

- Usuario.cs
- Auditoria.cs
- TransferenciaService.cs

## Flujo de trazabilidad

Una transferencia inicia desde un usuario autenticado, utiliza una cuenta origen y una cuenta destino, valida saldo, genera movimientos, registra auditoría y envía notificación.