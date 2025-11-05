
> Abra esta pagina en [https://ricardomamonxd.github.io/convercin-de-unidades-2/](https://ricardomamonxd.github.io/convercin-de-unidades-2/)

## Usar como extensión

Este repositorio puede ser añadido como una **extensión** en MakeCode.

* abra [https://makecode.microbit.org/](https://makecode.microbit.org/)
* haga clic en **New Project**
* haga clic en **Extensiones** en el menú del engranaje
* buscar **https://github.com/ricardomamonxd/convercin-de-unidades-2** e importar

## Edita este proyecto ![Insignia de estado de compilación](https://github.com/ricardomamonxd/convercin-de-unidades-2/workflows/MakeCode/badge.svg)

Para editar este repositorio en MakeCode.

* abra [https://makecode.microbit.org/](https://makecode.microbit.org/)
* haga clic en **Import** luego haga clic en **Import URL**
* pegue **https://github.com/ricardomamonxd/convercin-de-unidades-2** y haga clic en importar

## Vista previa de bloques

Esta imagen muestra el código de los bloques de la última confirmación en master.
Esta imagen puede tardar unos minutos en actualizarse.

![Una vista renderizada de los bloques](https://github.com/ricardomamonxd/convercin-de-unidades-2/raw/master/.github/makecode/blocks.png)

#### Metadatos (utilizados para búsqueda, renderizado)

* for PXT/microbit
<script src="https://makecode.com/gh-pages-embed.js"></script><script>makeCodeRender("{{ site.makecode.home_url }}", "{{ site.github.owner_name }}/{{ site.github.repository_name }}");</script>

## CI/CD del bot de trading

Este repositorio también aloja el código base del bot de trading autónomo. La
integración continua se ejecuta mediante GitHub Actions en `.github/workflows/ci.yml` y
realiza lo siguiente:

* instala el proyecto y las dependencias de desarrollo (`requirements-dev.txt`)
* ejecuta la batería de pruebas con `pytest`
* construye opcionalmente una imagen Docker en cada `push` a `main` y la publica si se
  configuran los secretos del registro

### Configuración de despliegue

Defina los siguientes secretos en la configuración del repositorio para habilitar la
publicación de la imagen:

* `REGISTRY_URL`: URL base del registro (por ejemplo `ghcr.io` o `registry.hub.docker.com`)
* `REGISTRY_USERNAME` y `REGISTRY_PASSWORD`: credenciales con permisos de push

Si los secretos no están presentes, el workflow construirá la imagen pero omitirá el push.
