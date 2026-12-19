# DataOps Online Retail

## 1. Descripción del proyecto

Proyecto de automatización de un proceso ETL utilizando Python, MySQL y Jenkins, aplicado a un conjunto de datos de ventas minoristas.

## 2. Problemática

El procesamiento manual de grandes volúmenes de información comercial puede generar demoras, errores e inconsistencias. Además, dificulta la actualización y disponibilidad de los datos para su análisis.

## 3. Solución implementada

Se desarrolló un proceso ETL que permite:

- Extraer información del archivo Online Retail.
- Transformar y limpiar los datos mediante Python.
- Separar y preparar los datos procesados.
- Cargar la información en una base de datos MySQL.
- Automatizar la ejecución del proceso mediante Jenkins.
- Enviar notificaciones por correo electrónico sobre el resultado de la ejecución.

## 4. Tecnologías utilizadas

- Python
- Pandas
- MySQL
- Jenkins
- Git
- GitHub

## 5. Estructura del proyecto

```text
DataOps_Online_Retail/
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── explore.py
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── Jenkinsfile
└── requirements.txt
```

## 6. Automatización

Jenkins permite ejecutar las etapas del proceso ETL y verificar su resultado. Se configuraron notificaciones por correo electrónico para informar sobre la ejecución del pipeline.

## 7. Control de versiones

Git permite registrar los cambios realizados en el proyecto, mientras que GitHub facilita el almacenamiento remoto y la colaboración mediante ramas.

## 8. Conclusión

La implementación permite automatizar el procesamiento de información comercial y centralizar los datos en MySQL. Además, el uso de Jenkins, Git y GitHub facilita la ejecución, el seguimiento y el control de versiones del proyecto.