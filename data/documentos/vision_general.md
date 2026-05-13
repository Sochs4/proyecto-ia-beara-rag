# Beara — Sistema Bancario Digital

## Descripción General

El sistema bancario digital permite administrar clientes, cuentas bancarias, transferencias, movimientos financieros, autenticación, auditoría y notificaciones.

El objetivo principal es ofrecer una plataforma segura y escalable para operaciones financieras digitales.

## Módulos Principales

### Clientes
Permite registrar y administrar clientes bancarios.

### Cuentas Bancarias
Administra cuentas de ahorro y monetarias.

### Transferencias
Gestiona transferencias entre cuentas bancarias.

### Movimientos
Registra depósitos, retiros y transferencias.

### Autenticación
Controla acceso y seguridad de usuarios.

### Auditoría
Registra acciones críticas del sistema.

### Notificaciones
Envía alertas y confirmaciones de operaciones.

---

## Objetivos del Sistema

- Garantizar seguridad financiera.
- Mantener trazabilidad completa.
- Permitir auditoría de operaciones.
- Escalar horizontalmente.
- Facilitar análisis de impacto.
- Centralizar lógica bancaria.

---

## Tecnologías

- ASP.NET Core
- SQL Server
- Docker
- Kubernetes
- Redis
- JWT Authentication
- API REST
- Microservicios

---

## Arquitectura

El sistema utiliza arquitectura basada en capas:

- Presentation Layer
- Application Layer
- Domain Layer
- Infrastructure Layer

---

## Seguridad

Todas las operaciones críticas requieren autenticación y autorización.

Las transferencias deben validar:

- saldo disponible
- cuenta activa
- autenticidad del usuario

---

## Trazabilidad

Toda operación debe registrar:

- usuario
- fecha
- tipo de operación
- resultado
- dirección IP

---

## Escenarios Críticos

### Transferencia Exitosa

1. Usuario inicia transferencia.
2. Sistema valida saldo.
3. Se descuenta saldo.
4. Se acredita cuenta destino.
5. Se generan movimientos.
6. Se registra auditoría.
7. Se envía notificación.

### Transferencia Fallida

1. Sistema detecta error.
2. No debe descontarse saldo.
3. Se registra auditoría.
4. Se notifica error.