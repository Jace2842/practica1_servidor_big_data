# README.md

# Entregable 1

Este proyecto es una aplicación web construida con Flask que proporciona funcionalidades de inicio de sesión, cierre de sesión y acceso a endpoints seguros. A continuación se detallan las instrucciones de configuración y uso.

## Requisitos

- Python 3.x
- Flask

## Instalación

1. Clona este repositorio en tu máquina local:
   ```
   git clone <URL-del-repositorio>
   ```

2. Navega al directorio del proyecto:
   ```
   cd entregable1
   ```

3. Instala las dependencias necesarias:
   ```
   pip install Flask
   ```

## Uso

1. Ejecuta la aplicación:
   ```
   python app.py
   ```

2. Accede a la aplicación en tu navegador en `http://127.0.0.1:5000`.

## Endpoints

- **POST /login**: Inicia sesión y establece una sesión de usuario.
- **POST /logout**: Cierra la sesión del usuario.
- **GET /inseguro**: Endpoint accesible sin autenticación.
- **GET /seguro**: Endpoint que requiere autenticación y debe ser accedido a través de HTTPS.

## Notas

- Asegúrate de cambiar la clave secreta en producción.
- Este proyecto está configurado para funcionar con sesiones seguras y cookies.

## Comandos para Git

Para crear un repositorio Git para este proyecto, puedes usar los siguientes comandos:

1. Navega al directorio del proyecto:
   ```
   cd c:\Users\jesus\Desktop\desarrollo_de_servidor_y_big_data\entregable1
   ```

2. Inicializa un nuevo repositorio Git:
   ```
   git init
   ```

3. Agrega todos los archivos al área de preparación:
   ```
   git add .
   ```

4. Realiza un commit de los archivos en el repositorio:
   ```
   git commit -m "Initial commit"
   ```

5. (Opcional) Si deseas vincular este repositorio local a un repositorio remoto (por ejemplo, en GitHub), puedes agregar la URL remota:
   ```
   git remote add origin <remote-repository-URL>
   ```

6. (Opcional) Envía los cambios al repositorio remoto:
   ```
   git push -u origin master
   ```