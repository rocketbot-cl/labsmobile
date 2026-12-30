



# Labsmobile
  
Módulo para enviar SMS a través de LabsMobile  

*Read this in other languages: [English](Manual_labsmobile.md), [Português](Manual_labsmobile.pr.md), [Español](Manual_labsmobile.es.md)*
  
![banner](imgs/banner-labsmobile.png)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Descripción de los comandos

### Enviar SMS
  
Para enviar un SMS debes crear una cuenta en https://www.labsmobile.com/
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Usuario||user@test.com|
|Contraseña||*******|
|Numero Destino||56999999999|
|Mensaje||Este es un mensaje de prueba|
|Tiempo de espera opcional (segundos)|Tiempo máximo de espera de la respuesta de labsmobile, en segundos. Por defecto 60 segundos.|60|
|Asignar resultado a variable||Variable|
