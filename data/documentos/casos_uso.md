# Casos de Uso

## Registrar Cliente

Actor: Administrador bancario.

Flujo:

1. Ingresa datos del cliente.
2. El sistema valida identificación única.
3. Se registra el cliente.
4. Se genera auditoría.

## Crear Cuenta Bancaria

Actor: Administrador bancario.

Flujo:

1. Selecciona cliente.
2. Define tipo de cuenta.
3. El sistema crea la cuenta.
4. Se registra auditoría.

## Realizar Transferencia

Actor: Cliente autenticado.

Flujo:

1. Ingresa cuenta origen.
2. Ingresa cuenta destino.
3. Ingresa monto.
4. El sistema valida saldo.
5. Se realiza transferencia.
6. Se generan movimientos.
7. Se registra auditoría.
8. Se envía notificación.

## Consultar Movimientos

Actor: Cliente autenticado.

Flujo:

1. Selecciona cuenta.
2. El sistema muestra movimientos asociados.