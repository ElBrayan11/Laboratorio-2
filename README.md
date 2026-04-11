# Sistema de Gestión de Personal y Formación - Laboratorio ITM

## 1. Información General

| Campo | Detalle |
|---|---|
| **Nombre del proyecto** | Sistema de Gestión de Laboratorios - Grupo 8 |
| **Integrantes** | Ivan Andres Blanco · Brayan David Mejia Serna |
| **Asignatura** | Aplicaciones y Servicios Web |
| **Programa** | Tecnología en Desarrollo de Software |
| **Institución** | Instituto Tecnológico Metropolitano (ITM) |
| **Fecha** | Abril 2026 |

---

## 2. Descripción del Sistema

Este proyecto implementa un servicio web RESTful para gestionar la información del **personal** vinculado a los laboratorios de la institución y su **formación académica y profesional**. El sistema reemplaza el almacenamiento temporal en memoria por una base de datos relacional PostgreSQL, garantizando la persistencia de los datos.

### Entidades implementadas

- **Personal**: almacena los datos generales de cada persona vinculada al laboratorio (nombre, documento, correo, teléfono, cargo y estado de actividad).
- **Formación**: almacena los registros académicos o profesionales asociados a cada persona (nivel de formación, título obtenido, institución y fecha de finalización).

Una persona puede tener múltiples registros de formación; cada registro de formación pertenece a una única persona, relación manejada mediante el campo `idPersona`.

### Arquitectura por capas

El proyecto sigue una arquitectura modular separada en cinco capas:

| Capa | Archivo | Responsabilidad |
|---|---|---|
| `db` | `db.py` | Configuración de la conexión a PostgreSQL, motor SQLAlchemy, sesión y función `get_db()` |
| `models` | `models/laboratorios.py` | Definición de las tablas `Personal` y `Formacion` como clases SQLAlchemy |
| `schemas` | `schemas/laboratorios.py` | Esquemas Pydantic para validación de entrada y salida (`Create`, `Update`, `Out`) |
| `crud` | `crud/laboratorios.py` | Funciones de acceso a base de datos (crear, listar, obtener por ID, actualizar, eliminar) |
| `api` | `api/laboratorios.py` | Definición de endpoints REST organizados mediante `APIRouter` de FastAPI |

---

## 3. Configuración del Entorno

### Crear y activar el entorno virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar en Linux/macOS
source venv/bin/activate

# Activar en Windows
venv\Scripts\activate
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Contenido de `requirements.txt`

```
fastapi
uvicorn
sqlalchemy
psycopg2-binary
python-dotenv
```

### Configurar variables de entorno

Crear un archivo `.env` en la raíz del proyecto con el siguiente contenido (reemplazar los valores según las credenciales del entorno):

```env
DATABASE_URL=postgresql://usuario:contraseña@host:puerto/nombre_base_datos
```

> **Nota:** El archivo `.env` está incluido en `.gitignore` para proteger las credenciales. No se debe subir al repositorio.

---

## 4. Configuración de la Base de Datos

### Conexión a PostgreSQL (`db.py`)

El archivo `db.py` gestiona toda la configuración de la conexión:

- **`engine`**: motor de conexión creado con `create_engine()` a partir de la URL leída desde `.env`.
- **`session`**: fábrica de sesiones configurada con `sessionmaker` (sin autocommit ni autoflush).
- **`Base`**: clase base declarativa de SQLAlchemy de la que heredan todos los modelos.
- **`get_db()`**: función generadora usada como dependencia en los endpoints; abre una sesión, la entrega al endpoint y garantiza su cierre al finalizar.

```python
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
```

### Schema asignado

Las tablas del proyecto están creadas dentro del schema **`grupo_8`**, asignado por el docente. Esto se especifica en cada modelo mediante `__table_args__ = {"schema": "grupo_8"}`.

---

## 5. Ejecución del Proyecto

```bash
# Desde la carpeta que contiene el paquete Trabajo2
uvicorn Trabajo2.main:app --reload
```

| Recurso | URL |
|---|---|
| API base | `http://127.0.0.1:8000` |
| Documentación Swagger | `http://127.0.0.1:8000/docs` |
| Documentación ReDoc | `http://127.0.0.1:8000/redoc` |
| Health check | `http://127.0.0.1:8000/` |

---

## 6. Endpoints Implementados

### Personal

| Método | Endpoint | Descripción |
|---|---|---|
| `POST` | `/personal/` | Registrar una nueva persona |
| `GET` | `/personal/` | Listar todas las personas |
| `GET` | `/personal/{id_persona}` | Consultar una persona por ID |
| `PUT` | `/personal/{id_persona}` | Actualizar los datos de una persona |
| `DELETE` | `/personal/{id_persona}` | Eliminar una persona |

**Cuerpo de ejemplo — `POST /personal/`**
```json
{
  "idCargo": 1,
  "nombre": "Ivan Andres Blanco",
  "documento": "1234567890",
  "correo": "ivan.blanco@itm.edu.co",
  "telefono": "3001234567",
  "estado": true
}
```

### Formación

| Método | Endpoint | Descripción |
|---|---|---|
| `POST` | `/formacion/` | Registrar un nuevo registro de formación |
| `GET` | `/formacion/` | Listar todos los registros de formación |
| `GET` | `/formacion/{id_formacion}` | Consultar un registro por ID |
| `PUT` | `/formacion/{id_formacion}` | Actualizar un registro de formación |
| `DELETE` | `/formacion/{id_formacion}` | Eliminar un registro de formación |

**Cuerpo de ejemplo — `POST /formacion/`**
```json
{
  "idPersona": 1,
  "nivelDeFormacion": "Profesional",
  "tituloObtenido": "Ingeniero de Sistemas",
  "institucion": "Universidad de Antioquia",
  "fechaFinal": "2022-11-30"
}
```

---

## 7. Evidencias de Funcionamiento

### Ejecución del servidor

Al ejecutar `uvicorn Trabajo2.main:app --reload`, la consola muestra:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Application startup complete.
```

### Interfaz Swagger (`/docs`)

FastAPI genera automáticamente la documentación interactiva en `/docs`, donde se pueden probar todos los endpoints directamente desde el navegador.

### Pruebas de los endpoints

A continuación se describe el flujo de pruebas realizado:

**1. Crear registro en Personal (`POST /personal/`)**
- Se envía el JSON con los datos de la persona.
- Respuesta: `200 OK` con el objeto creado incluyendo el `idPersona` generado automáticamente.

**2. Listar Personal (`GET /personal/`)**
- Respuesta: arreglo JSON con todos los registros existentes en la tabla `personal` del schema `grupo_8`.

**3. Consultar por ID (`GET /personal/{id_persona}`)**
- Se indica el ID de la persona a consultar.
- Respuesta: objeto JSON con los datos de esa persona, o `404` si no existe.

**4. Actualizar Personal (`PUT /personal/{id_persona}`)**
- Se envía el JSON con los nuevos valores.
- Respuesta: objeto actualizado o `404` si no se encuentra.

**5. Eliminar Personal (`DELETE /personal/{id_persona}`)**
- Respuesta: objeto eliminado o `404` si no se encuentra.

Las mismas pruebas se realizaron para la entidad **Formacion** con los endpoints correspondientes.

### Persistencia en base de datos

Los registros creados a través de los endpoints se verificaron directamente en PostgreSQL (schema `grupo_8`), confirmando que los datos persisten correctamente entre reinicios del servidor.

---

## 8. Control de Versiones

**Repositorio:** [https://github.com/ElBrayan11/Laboratorio-2](https://github.com/ElBrayan11/Laboratorio-2)

### Historial de commits

| Hash | Autor | Mensaje |
|---|---|---|
| `8334943` | Ivan Blanco | Merge branch 'main' of https://github.com/ElBrayan11/Laboratorio-2 |
| `15da98d` | Ivan Blanco | Aporte: configuración principal de la aplicación |
| `3326850` | Brayan Mejia | Aporte: endpoints REST Personal y Formacion |
| `19c436f` | Brayan Mejia | Aporte: funciones CRUD Personal y Formacion |
| `84e0b0a` | Ivan Blanco | Aporte: schemas Pydantic Personal y Formacion |
| `7a73ef3` | Ivan Blanco | Aporte: modelos SQLAlchemy |
| `ab838e0` | Brayan Mejia | Aporte: configuración de base de datos y db.py |
| `b4c6574` | Brayan Mejia | Primer commit |

### Aportes por integrante

**Ivan Andres Blanco**
- Configuración principal de la aplicación (`main.py`)
- Modelos SQLAlchemy para `Personal` y `Formacion` (`models/laboratorios.py`)
- Esquemas Pydantic (`schemas/laboratorios.py`): `PersonalCreate`, `PersonalUpdate`, `PersonalOut`, `FormacionCreate`, `FormacionUpdate`, `FormacionOut`

**Brayan David Mejia Serna**
- Configuración de la base de datos y archivo `db.py`
- Funciones CRUD completas para ambas entidades (`crud/laboratorios.py`)
- Endpoints REST organizados mediante `APIRouter` (`api/laboratorios.py`)

---

## 9. Conclusiones

### Principales aprendizajes

- Se comprendió la importancia de separar la lógica en capas (`models`, `schemas`, `crud`, `api`, `db`) para mantener un código organizado, mantenible y escalable.
- Se aprendió a integrar SQLAlchemy como ORM para mapear clases Python a tablas PostgreSQL, eliminando la necesidad de escribir SQL directamente.
- Se aplicó el patrón de inyección de dependencias con `Depends(get_db)` para gestionar correctamente el ciclo de vida de las sesiones de base de datos en cada endpoint.
- Se entendió la diferencia entre almacenamiento temporal en memoria y persistencia real en base de datos, y por qué esta última es indispensable en aplicaciones productivas.
- Se consolidó el uso de Git y GitHub para el trabajo colaborativo, distribuyendo responsabilidades claras entre los integrantes del equipo mediante commits descriptivos.

### Dificultades encontradas

- La configuración inicial del `DATABASE_URL` con el schema específico (`grupo_8`) requirió ajustar los argumentos de tabla en cada modelo (`__table_args__`) para que SQLAlchemy apuntara al schema correcto.
- Se presentaron problemas iniciales con la importación de módulos al ejecutar la aplicación como paquete (prefijo `Trabajo2.`), que se resolvieron ajustando la forma de ejecución con `uvicorn Trabajo2.main:app`.
- La sincronización del trabajo entre los dos integrantes mediante ramas y merge requirió atención para evitar conflictos en el repositorio.

### Soluciones aplicadas

- Se usó el archivo `.env` junto con `python-dotenv` para centralizar la configuración de la conexión a la base de datos sin exponer credenciales en el código fuente.
- Se definió `__table_args__ = {"schema": "grupo_8"}` en ambos modelos para conectar correctamente al schema asignado.
- Se resolvió el problema de importaciones ejecutando la aplicación siempre desde el directorio padre del paquete.
