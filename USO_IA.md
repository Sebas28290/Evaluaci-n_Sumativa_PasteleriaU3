Asistente de IA (Gemini): Utilizado como guía de apoyo y consultas durante el desarrollo del proyecto en Django

- Partes del proyecto desarrolladas con apoyo de IA
El diseño de CSS dentro de los htmls (catalogo, detalle, comprobante)

Motivo: Al no manejar en profundidad el diseño de interfaces en HTML y CSS, utilicé la IA como guía para estructurar las plantillas utilizando el formato utilizado en clases (tarjetas del catálogo, barra de filtros, alertas y tabla del comprobantes).

A partir de esa estructura, me ajusté a las etiquetas y comandos de plantillas de Django trabajadas en la asignatura (como los extends, block, for, empty, if, urls y crsf_token) para mostrar correctamente los datos enviados desde las vistas realizadas.

Consultas que fueron puntuales de sintaxis y comandos de Django a utilizar:
El uso para aplicar redirect y como guia de apoyo en la realización de todos los htmls realizados y el uso para aplicar los GET, POST en vistas. 

Desallorados por parte mia:

Configuración del proyecto y entorno virtual, creación del entorno virtual, instalación de dependencias (Django y Pillow), creación de los requerimientos, creación del proyecto y app (config, catalogo) y configuración de settings.py y la creación de rutas.

Modelo de datos: La realización de las clases de "Linea", "Producto y "Encargo", sus relaciones fueron creadas todas por parte mia, la generación de codigos unicos con la importación de uuid, la carpeta de imagenes y las funciones de formatos en pesos chilenos.

Templates: Su organización y el uso de los comandos trabajados en 
clases(como los extends, block, for, empty, if, urls y crsf_token)

Panel de admin: Todo lo realizado en admin.py fue realizado por parte mia el listado, filtrado y busquedas en el admin, la creación de grupos y usuarios con permisos, datos de pruebas y la carga de imagenes.

Vistas: Las funciones de inicio catalogo y detalle producto, el filtrado de la función de inicio, la función de detalle producto el manejo de errores 404, control y descuento de stock y comprobante de encargo.


Prueba Sumativa - Unidad 4: Desarrollo de API REST



Asistente de IA (Gemini): Utilizado como guía de apoyo y consultas durante el desarrollo del proyecto en Django
Con apoyo de IA

Serializers y Vistas de API: Consulta sobre la sintaxis de Django REST Framework (ModelSerializer, las diferentes vistas y permisos de acceso) como guía base para transformar los modelos (Linea, Producto, Encargo) a formato JSON y manejar las respuestas HTTP, en lo cual todo lo verificaba de manera manual ante errores.

Apoyo en endpoints: Orientación en la estructura de los métodos (GET, POST, PATCH), validación de permisos para usuarios staff y vinculación del usuario autenticado en los encargos. Cada bloque fue agregado manualmente al proyecto, revisando y probando su funcionamiento paso a paso.

Desarrollado por el estudiante:

Configuración del entorno y dependencias: Instalación de djangorestframework y djangorestframework-simplejwt, actualización del archivo requirements.txt, configuración de instalación de apps, el rest_framework y simple_jwt en settings.py, además de la creación del archivo gitignore y la redacción del README.md.

Rutas de la API: Creación y organización de las rutas en urls bajo el uso de /api/ para conectar los endpoints de productos, líneas, encargos y el uso de tokens JWT como (/api/token/ y /api/token/refresh/).

• Comprensión y el agregado de código: La revisión, adaptación y comprensión de la lógica utilizada en los serializers y API, junto a las vistas agregadas, aplicando los comandos y estructuras vistas en la asignatura (como el uso de fields, read_only_fields, validaciones personalizadas, consultas con el ORM de Django y listas en las respuestas JSON)

• Pruebas y la agregación de datos: Todo lo implmentación de datos fue realizada completamente por mi y también revisión de pruebas ante cada funcionalidad y las consultas a todos los endpoints (GET, POST, PATCH) mediante Thunder Client utilizando los tokens al pedirselos a la api/token, y también la verificaciones de restricciones por acceso según el rol y actualización de registros (usuarios, productos, encargos)