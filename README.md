# Instrucciones de Instalacion

Primero clonar el repositorio y acceder al directorio del proyecto.

```bash
git clone https://github.com/Harold875/django-basic-ecommerce.git

cd django-basic-ecommerce/
```

## Backend

Se utiliza "uv" (gestor de paquetes de Python) para la instalacion. Si no se tiene uv instalado, revisar la documentacion de "uv", aqui: https://docs.astral.sh/uv/


### Pasos

Acceder al directorio backend del proyecto.

```bash
cd backend/
```

Instala las dependencias y la versión de Python específica del proyecto en el entorno virtual.

```bash
uv sync
```

Aplicar migraciones a la base de datos y ejecutar el proyecto.

```bash
uv run manage.py migrate

uv run manage.py runserver
```

Y ya con esto se estaria ejecutando el proyecto en el puerto 8000.
http://127.0.0.1:8000/


#### Paso opcional

De forma opcional, el proyecto tiene un par de comandos para agregar datos de prueba a la base de datos.

Estos comandos se puede utilizar despues de aplicar las migraciones (`uv run manage.py migrate`) a la base de datos.

Los comandos son los siguientes:

- Esto comando crea un usuario administrador llamado "admin" y crea 4 elementos en la tabla de productos.

    ```bash
    uv run manage.py populate_db
    ```

- Este comando crea 2 usuarios (no administradores), si en la base de datos existen menos de 2 usuarios.

    ```bash
    uv run manage.py users_test
    ```

- Este comando crea un `Cart` y agrega 3 productos a `CartItem` para el ultimo usuario en la base de datos.

    ```bash
    uv run manage.py cart_test
    ```

**Recomendacion**

Ejecutar los 3 comandos en el siguiente orden:

```bash
uv run manage.py populate_db
uv run manage.py users_test
uv run manage.py cart_test
```

##### Credenciales de los usuarios creados:

Aqui estan las credenciales de los usuarios creados con los comandos `populate_db` y `users_test`

- Usuario admin:

    username: `admin`

    password: `test`

- Usuarios no administadores:

    * usuario_01

        username: `yugi`

        password: `test_yugi`

    * usuario_02

        username: `yusei`

        password: `test_yusei`