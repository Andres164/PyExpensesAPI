# PyExpenses API

La API REST de PyExpenses, la aplicación para el control de gastos personales desarrollada con Python utilizando APIFlask.

## 🚀 Tecnologías

- Python + APIFlask + SQLAlchemy
- PostgreSQL (Neon - serverless)
- Docker
- Google Cloud Run
- Marshmallow (validación)

### ¿Por qué APIFlask?

Es una extensión de Flask para construir APIs REST. Es constantemente actualizada y tiene una buena documentación, es una de las opciones más usadas alomento de hacer APIs rest con Flask.

### ¿Que es Neon?

Es una plataforma que ofrece hosting serverless de bases de datos, simplifica en gran medida el hosteo de la base de datos y mantiene los gastos bajos escalando a cero después de unos minutos de inactividad.

## 📄 Documentación (OpenAPI)

La API está completamente documentada con OpenAPI, incluyendo:

- Endpoints disponibles
- Esquemas de request y response
- Validaciones
- Ejemplos de uso

## ✅ Validación de datos

Se implementa validación mediante schemas de APIFlask (Extendidos de Marshmallow):

- Validación de fechas
- Longitud de strings
- Rangos numéricos
- Campos requeridos y opcionales
- Valores por defecto

## 🐳 Contenerización

La aplicación está dockerizada utilizando una imagen base del repositorio oficial de Python, se usó una versión `python:slim`, optimizada para reducir el tamaño final de la imagen, quedando en unos 250MB.

## ☁️ Despliegue

Desplegada en Google Cloud Run.

- Configurado para escalado automático hasta 0 para optimizar los costos de operación.  
- Administración de claves de acceso usados por la API con Secret Manager de Google Cloud

## 🐘 Base de datos

PostgreSQL serverless utilizando Neon.

---

## 🔧 Mejoras futuras

- Autenticación con JWT
- Migración a SQLAlchemy 2.0 (API moderna), actualmente se usa la API de legado para consultas a la base de datos
- Mejora de documentación OpenAPI:
  - Mensajes de error personalizados
  - Estandarización de respuestas
- Implementación de rate limiting
