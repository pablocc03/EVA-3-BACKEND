# Instalación
![](pantallazos/1.png)

# Migraciones

![](pantallazos/makemigrations.png)
![](pantallazos/migrate.png)

# models.py
![](pantallazos/models.png)

# serializers.py
![](pantallazos/serializers.png)

# settings.py
![](pantallazos/settings.png)

# urls.py
![](pantallazos/urls.png)

# views.py
![](pantallazos/views.png)

# python manage.py runserver
![](pantallazos/runserver.png)


# API RESTful – Gestión de Tareas

Este proyecto implementa una API RESTful desarrollada con Django REST Framework que permite administrar tareas (CRUD: Crear, Leer, Actualizar y Eliminar).

Cada tarea tiene los siguientes atributos:

| Campo       | Tipo         | Descripción                              |
|--------------|--------------|------------------------------------------|
| id         | Integer (AutoField) | Identificador único de la tarea |
| titulo     | CharField    | Nombre o descripción breve de la tarea  |
| hecho`     | BooleanField | Indica si la tarea está completada      |
| created_at | DateTimeField| Fecha y hora de creación automática     |

---

## Estructura del Proyecto

tareas_api/

├── tareas/

│   ├── migrations/

│   ├── __init__.py

│   ├── admin.py

│   ├── apps.py

│   ├── models.py          # Define el modelo Tarea

│   ├── serializers.py     # Serializa los datos entre modelo y JSON

│   ├── views.py           # Lógica CRUD usando ModelViewSet

│   └── tests.md           # Pantallazos de Postman

│

├── tareas_api/

│   ├── settings.py        # Configura Django y DRF

│   ├── urls.py            # Enrutamiento principal (usa router de DRF)

│

└── manage.py

---
# Endpoints de la API

| Método   | Endpoint               | Descripción                        | Código de respuesta            |
| -------- | ---------------------- | ---------------------------------- | ------------------------------ |
| GET    | /api/v1/tareas/      | Listar todas las tareas            | 200 OK                         |
| POST   | /api/v1/tareas/      | Crear una nueva tarea              | 201 Created / 400 Bad Request  |
| GET    | /api/v1/tareas/{id}/ | Obtener una tarea específica       | 200 OK / 404 Not Found         |
| PUT   | /api/v1/tareas/{id}/ | Actualizar una tarea completamente | 200 OK / 400 Bad Request       |
| PATCH  | /api/v1/tareas/{id}/ | Actualizar parcialmente una tarea  | 200 OK                         |
| DELETE | /api/v1/tareas/{id}/ | Eliminar una tarea                 | 204 No Content / 404 Not Found |

---
# Diagrama de Flujo

[ Cliente (Postman / curl) ]

           |

        Peticiones HTTP (JSON)

           |

    [ Django REST Framework ]

           |

   [ Serializers (validan datos) ]

           |

     [ Modelos Django ORM ]

           |

     [ Base de datos SQLite3 ]

## Cliente (Postman/Curl):
Envía solicitudes HTTP en formato JSON para crear, leer, actualizar o eliminar tareas.

## Peticiones HTTP (JSON):
Contienen los datos y comandos que viajan entre el cliente y el servidor usando el protocolo HTTP.

## Django REST Framework:
Recibe las peticiones, las interpreta y las dirige a las vistas y serializadores adecuados.

## Serializers (validan datos):
Verifican que los datos sean correctos y los transforman entre JSON y objetos Python del modelo.

## Modelos Django ORM:
Representan las estructuras de datos en Python y gestionan la comunicación con la base de datos.

## Base de datos SQLite3:
Almacena de forma permanente la información de las tareas (crear, leer, actualizar y eliminar).

# Reglas REST
Stateless: 

La API no guarda el estado de la sesión entre peticiones.

Cada solicitud HTTP contiene toda la información necesaria (cabeceras, cuerpo, autenticación, etc.) para ser procesada de manera independiente.

Esto garantiza escalabilidad y simplicidad.
#
JSON: 

El formato JSON (JavaScript Object Notation) se utiliza para enviar y recibir datos entre cliente y servidor.
Ventajas:

- Ligero y fácil de leer.

- Compatible con múltiples lenguajes.

- Permite estructurar objetos y listas de manera clara.
#
Versionado de la API: 

La API se encuentra versionada mediante el prefijo /api/v1/.

Esto permite realizar cambios futuros (por ejemplo /api/v2/) sin afectar a las aplicaciones que dependan de versiones anteriores.
#
Idempotencia: 
Un método es idempotente si produciría el mismo resultado al ejecutarse varias veces seguidas.
En esta API:

- GET, PUT, DELETE son idempotentes.

- POST no lo es (cada ejecución crea un nuevo recurso).

Ejemplo:

- Hacer DELETE /tareas/1/ varias veces eliminará la tarea una vez; las siguientes devolverán 404 Not Found.