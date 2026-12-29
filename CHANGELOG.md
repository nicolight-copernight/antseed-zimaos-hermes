# Historial de versiones

## 1.3.0 — 2026-12-28

- Corregido el error de sintaxis que mataba toda la parte interactiva de la interfaz (la lista no cargaba, el desplegable salía vacío y cambiar principal/respaldo no hacía nada).
- La lista de modelos gratis, los preseleccionados, el desplegable de prueba y el aviso de «ya no se ofrece gratis» vienen escritos desde el servidor leyendo los registros; la lista se sigue refrescando cada 1 hora.
- Interfaz en español, inglés y chino simplificado, con icono 🌐 junto al selector; el idioma elegido se guarda y se restaura al abrir. Se traduce todo, incluido el pie.
- Pie de página: «Hecho con ❤️ por Nicolight Copernight — San Salvador, El Salvador» (en chino: 圣萨尔瓦多，萨尔瓦多).
- README en español, inglés (`README.en.md`) y chino simplificado (`README.zh.md`), enlazados entre sí.

## 1.2.2 — 2026-12-28

- La interfaz ya no se queda en «revisando…»: atiende varias peticiones a la vez, la lista y los preseleccionados se muestran sin esperar al comprador y el navegador reintenta solo si algo tarda.
- Corregido el guardado de notificaciones Gotify/ntfy, que fallaba con un error interno y nunca enviaba el aviso de prueba. Ahora la interfaz dice si el aviso salió y por qué falló si no salió.
- La hora de la lista se muestra en la zona horaria configurada.
- La contraseña de la interfaz solo se activa cuando el dueño pone la suya en el YAML; con el valor de ejemplo no deja fuera a nadie ni protege con una clave pública.

## 1.2.1 — 2026-12-28

- Enlaces al artículo paso a paso y a la guía manual para quien prefiera hacerlo a mano.

## 1.2.0 — 2026-12-28

- La interfaz web pide usuario y contraseña (autenticación básica). Valores por defecto en el YAML (`ANTSEED_UI_USER` / `ANTSEED_UI_PASS`), cambiables en los ajustes de la app.

## 1.1.1 — 2026-12-28
- Documentada la versión de Hermes probada (v1.1.0) y que los respaldos del mismo proveedor no necesitan perfiles en esa versión.

## 1.1.0 — 2026-12-28
- Elección automática de los mejores modelos gratis en la instalación inicial y con botón.
- Selector español/inglés en interfaz y notificaciones.
- Notificaciones opcionales Gotify/ntfy si un modelo deja de ofrecerse gratis.
- Desplegable para probar cualquier modelo seleccionado y aviso si ya no se ofrece.
- Instrucciones para Docker puro.

## 1.0.0 — 2026-12-28
- App de ZimaOS con icono e interfaz web en el puerto 8378.
- Lista solo modelos gratis, refresco cada 1 hora.
- Elegir principal y hasta 6 respaldos y aplicarlos a Hermes.
- Instalador automatizado con verificaciones previas.
