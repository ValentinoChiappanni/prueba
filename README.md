# IoT: InfluxDB, MOSQUITTO y Telegraf

El proyecto realiza el despliegue de una solución IoT que consta de los siguientes componentes:

![Arquitectura](./doc/arch.drawio.svg)

## InfluxDB

Base de datos de series de tiempo.

- [Imagen en Docker Hub](https://hub.docker.com/_/influxdb)
- Los datos son persistidos incluso si se destruye el contenedor
- **LOS ARCHIVOS DE BASE DE DATOS NO ESTÁN PERSISTIDOS EN EL REPOSITORIO GIT**
- InfluxDB tiene una interfaz de administración pero no está expuesta
- [Configuración InfluxDB OSS v2](https://docs.influxdata.com/influxdb/v2/reference/config-options/)

## MOSQUITTO

Broker de mensajes que implementa el protocolo MQTT.

- [Imagen en Docker Hub](https://hub.docker.com/_/eclipse-mosquitto)

## Publisher

Script de Python que sirve para emular la carga de dispositivos IoT. Revise el programa para ver qué variables de entorno admite.

## Telegraf

Permite integrar MQTT e InfluxDB, básicamente inserta los mensajes de MQTT en la base de datos InfluxDB.

## Archivos

- `doc/` - Documentación
- `publisher/test.py` - Programa de prueba en Python
- `publisher/Dockerfile` - Archivo que empaqueta el publisher en un contenedor de Docker
- `telegraf/telegraf.conf` - Archivo de configuración de Telegraf
- `mqtt/mosquitto.conf` - Archivo de configuración de Mosquitto

## REQUERIMIENTOS

1. Se debe realizar un despliegue utilizando `docker-compose`:
   - Se debe incluir en el repositorio de GitHub todos los archivos necesarios para inicializar el despliegue
   - Las bases de datos deben estar persistidas en un volumen de Docker
   - Las dependencias entre los distintos elementos deben estar correctamente configuradas para una correcta secuencia de inicio
   - Si el contenedor lo permite, debe incluir `healthchecks`
   - Respete la aislación de redes provista en el diagrama no estándar
   - La configuración para que el sistema levante debe estar incluida en el repositorio
   - ***D**on't **R**epeat **Y**ourself*: No repetir valores en variables de entorno, utilice *ANCHORS* y/o archivos `.env`

2. Realice el diagrama de la solución utilizando el modelo de diagramado [C4](c4model.com). **Precondición**: el punto 1 realizado

3. Implementar proxy reverso para implementar HTTPS. **Precondición**: el punto 2 realizado
   - Por cuestiones de permisos es mejor utilizar el puerto `8443` para HTTPS
   - Utilice certificados auto-firmados
   - En este caso los puertos de las URLs estarán en el mismo puerto (a diferencia de lo expresado en la arquitectura)
   - Debe adaptar el diagrama para incorporar las adaptaciones del proxy reverso

## PUNTAJE

| ÍTEM | PUNTAJE  |
| ---- | -------- |
| 1    | 7 PUNTOS |
| 2    | 2 PUNTOS |
| 3    | 1 PUNTO  |

## Seguimiento del TP

El seguimiento se hace en este repositorio. La anticipación le permite a el/los docentes realizar correcciones y seguimiento tempranos.

## Verificación del TP

Los pasos realizados por la persona evaluadora serán los siguientes:

- Clonar el repositorio con el comando `git clone <<URL DEL REPOSITORIO>>`

- Posicionarse en el directorio del repositorio y ejecutar el comando:
  
  ```bash
  docker compose --project-name iot up -d
  ```

- Ingresar a InfluxDB utilizando la URL y credenciales especificadas en el diagrama de arquitectura y documentación

- Verificar que los datos generados por el Publisher se estén grabando en la base de datos:
  
  ![Test](./doc/influxdb-test.png)

- Bajar el proyecto utilizando el comando:
  
  ```bash
  docker compose --project-name iot down -v
  ```
  
  **Adicionalmente, el profesor puede realizar preguntas adicionales a cualquiera de los integrantes del grupo para determinar la nota final.**
