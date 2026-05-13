# Reglas de Negocio — Sistema Bancario Digital

## Clientes

- Un cliente puede tener múltiples cuentas.
- Un cliente debe poseer identificación única.
- Un cliente puede estar activo o inactivo.

## Cuentas Bancarias

- Una cuenta pertenece a un único cliente.
- Una cuenta debe tener saldo disponible.
- Una cuenta puede bloquearse por seguridad.

## Transferencias

- Toda transferencia requiere cuenta origen y destino.
- El sistema valida saldo antes de transferir.
- Si falla la transferencia no debe descontarse saldo.
- Las transferencias generan movimientos financieros.
- Toda transferencia debe registrarse en auditoría.

## Movimientos

- Todo movimiento tiene fecha y monto.
- Todo movimiento pertenece a una cuenta.

## Auditoría

- Toda operación crítica genera auditoría.
- Debe almacenarse usuario y dirección IP.

## Notificaciones

- Se envían notificaciones al completar transferencias.
- Se notifican operaciones fallidas.