# Arquitectura General

## Arquitectura en Capas

El sistema utiliza arquitectura en capas para separar responsabilidades.

## Capas

### Presentation Layer

Contiene:

- Controllers
- APIs REST
- Middleware
- JWT Authentication

### Application Layer

Contiene:

- Casos de uso
- Servicios
- DTOs
- Validaciones

### Domain Layer

Contiene:

- Entidades
- Reglas de negocio
- Interfaces

### Infrastructure Layer

Contiene:

- SQL Server
- Repositorios
- Docker
- Redis
- Kubernetes

---

## Flujo General

1. Usuario realiza solicitud.
2. API valida autenticación.
3. Application Layer procesa lógica.
4. Domain valida reglas.
5. Infrastructure accede base de datos.
6. Se devuelve respuesta.