**BEC API Backend – Django REST API con JWT y Análisis de PDF**



Este proyecto consiste en una API REST desarrollada con Django REST Framework que permite autenticación mediante JWT, creación de procesos de validación y carga de archivos PDF para extracción automática de RFC. El objetivo principal es simular un flujo backend donde un usuario autenticado puede registrar validaciones y subir documentos para su análisis.



**URL's**



Git



Render

https://bec-api-backend.onrender.com



**Instrucciones para ejecutar el proyecto**

1. Debemos tener instalado Python 3.11+ y Git for Windows.
2. Abrir CMD como administrador de tareas.
3. Clonamos el repositorio 

&nbsp;   cd /d %USERPROFILE%\\Documents

&nbsp;   git clone https://github.com/villalobos-a/bec\_api\_backend.git

&nbsp;   cd bec\_api\_backend

4\. Corremos el proyecto local en Django.

5\. Crea y activa venv

&nbsp;   python -m venv venv

&nbsp;   venv\\Scripts\\actívate

6\. Instalamos dependencias

&nbsp;   pip install -r requirements.txt

7\. Migraciones

&nbsp;   python manage.py migrate

8\. Creamos usuario demo (local)

&nbsp;   python manage.py Shell

&nbsp;  Dentro del >>>:

&nbsp;   from django.contrib.auth.models import User

&nbsp;   User.objects.filter(username="demo").exists()

&nbsp;  Si sale False:

&nbsp;   User.objects.create\_user("demo", password="Demo12345!", email="demo@example.com")

&nbsp;   exit()

9\. Correr servidor local

&nbsp;   python manage.py runserver

&nbsp;  En el navegador abre:

&nbsp;   http://127.0.0.1:8000/

Prueba de endpoints

1. En otro CMD ingresamos de la siguiente forma:

&nbsp;   cd /d %USERPROFILE%\\Documents\\bec\_api\_backend

&nbsp;   venv\\Scripts\\actívate

2\. Obtenemos nuestro TOKEN

&nbsp;   curl -X POST http://127.0.0.1:8000/auth/login -H "Content-Type: application/json" -d "{\\"username\\":\\"demo\\",\\"password\\":\\"Demo12345!\\"}"

3\. Hacemos validación del TOKEN

&nbsp;   curl -X POST http://127.0.0.1:8000/validations -H "Authorization: Bearer TU TOKEN" -H "Content-Type: application/json" -d "{\\"title\\":\\"Prueba RFC\\"}"

NOTA (Donde dice TU TOKEN se pega el TOKEN que nos dio anteriormente)

4\. Subimos el PDF si ya tenemos uno

&nbsp;   curl -X POST http://127.0.0.1:8000/validations/ID/file -H "Authorization: Bearer TU TOKEN" -F "file=@prueba.pdf"

NOTA (Donde dice ID se pega el ID que nos dio anteriormente)





**Credenciales de usuario demo**



username: demo  

password: Demo12345!





**Breve explicación de decisiones técnicas**



* Se utilizó Django REST Framework para estructurar la API bajo principios REST y facilitar la creación de endpoints protegidos.
* La autenticación se implementó mediante JWT usando SimpleJWT para desacoplar la sesión del backend y permitir pruebas desde herramientas externas como curl o Postman. 
* Para el análisis de documentos PDF se integró pdfminer.six, permitiendo extraer texto directamente del archivo y detectar el RFC dentro del contenido. 
* El despliegue se realizó en Render utilizando Gunicorn como servidor WSGI para simular un entorno de producción accesible públicamente.



**Algunas referencias**



* https://github.com/jazzband/djangorestframework-simplejwt
* https://github.com/encode/django-rest-framework
* https://github.com/heroku/python-getting-started





Limitaciones y posibles mejoras



Actualmente este proyecto fue desarrollado como parte de una prueba técnica y con el objetivo principal de demostrar el flujo básico de autenticación, creación de validaciones y carga de archivos PDF para extraer información.

Una de las limitaciones es que se utiliza SQLite como base de datos, ya que es más sencilla para pruebas locales. En un proyecto real sería mejor utilizar una base de datos más robusta como PostgreSQL para soportar mayor volumen de información.



Tecnologías utilizadas



Django  

Django REST Framework  

JWT (SimpleJWT)  

pdfminer.six  

Gunicorn  

Render Deploy

