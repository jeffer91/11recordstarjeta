# Club 11 contra 11 — instalación gratuita

Estado: código inicial, sin credenciales. El registro está cerrado por diseño. No usar datos reales hasta probar seguridad y privacidad.

## 1. GitHub Pages
Settings > Pages > Source: GitHub Actions. El workflow publica únicamente site/. Si el workflow no aparece, crear Static HTML desde la interfaz y configurar path: site. Revisar Actions y la URL pública.

## 2. Firebase Ideas
Mantener Spark. Crear/confirmar Firestore en modo producción. Revisar TODAS las reglas vigentes (las reglas coincidentes se combinan mediante OR); ninguna regla pública debe cubrir 11records_suscriptores. No reemplazar reglas de otros proyectos. Crear una cuenta de servicio con mínimo acceso necesario, preferir proyecto separado si Ideas contiene datos sensibles. La cuenta IAM de Firestore puede acceder a otras colecciones del proyecto; evaluar este riesgo antes de desplegar. Habilitar Authentication Email/Password, crear usuario administrador con contraseña nueva y larga; obtener UID. Obtener ID de proyecto y API key pública de una aplicación web. No guardar contraseña o credenciales en Git.

## 3. Cloudflare
Crear Worker Free y Turnstile Free para jeffer91.github.io. Instalar Wrangler localmente (npx wrangler login). Desde backend/ configurar variables FIREBASE_PROJECT, FIREBASE_API_KEY, ADMIN_UID, SENDER_EMAIL. Mantener REGISTRATION_ENABLED=false. Usar npx wrangler secret put GOOGLE_SERVICE_ACCOUNT (JSON), TURNSTILE_SECRET, BREVO_API_KEY. Configurar y desplegar en entorno de prueba. La clave IAM es privada. Aplicar rate limiting al registro e inicio de sesión; revisar cuotas gratuitas y registros. Nunca registrar payloads de usuarios.

## 4. Correo
Crear Gmail independiente y Brevo Free. Verificar remitente, confirmar límites y política del proveedor. El Worker envía confirmación transaccional; no envía campañas masivas todavía. Para campañas, integrar listas Brevo por preferencia, sincronizar bajas en ambos sentidos, deduplicar por video/campaña y controlar cuota. No enviar campañas hasta validar el flujo. La baja de esta versión deja el registro bloqueado para evitar reactivación por terceros; implementar re-alta verificada y política de conservación antes de producción.

## 5. Publicación
Completar aviso de privacidad (responsable, contacto, plazos, derechos, proveedores, transferencias). Editar site/config.js con URL HTTPS del Worker, sitekey pública de Turnstile y enlace de YouTube. Habilitar REGISTRATION_ENABLED=true SOLO tras pruebas de registro, duplicados, confirmación, baja, administración, abuso, aislamiento de Ideas y revisión del aviso. El panel exporta solo la página visible (hasta 100), no una lista completa. No almacenar correos en GitHub.

## 6. Agenda y calendarios
ChatGPT puede actualizar site/data/agenda.json con fuentes públicas verificadas. Estructura: {updatedAt: ISO UTC, matches:[{id: identificador estable ASCII, home, away, competition, start: ISO con zona, end: ISO opcional, featured: boolean, source: URL, sequence: entero}], calendars: lista previa}. No publicar horarios no confirmados. Conservar identificadores; incrementar sequence ante cambios. Mantener calendarios previos. El workflow genera ICS por equipos y general. La duración por defecto es estimada (2 horas). La suscripción desde Google Calendar no requiere OAuth; el usuario añade la URL y Google controla la frecuencia de actualización. No prometer actualización inmediata. Para cubrir equipos no destacados se necesitan fuentes y calendarios adicionales.

## 7. YouTube y envíos
site/data/videos.json: {updatedAt: ISO UTC, videos:[{id,title,url,publishedAt}]}. Falta ID/URL del canal. Implementar detección automática por feed y una cola de envíos con control de duplicados y bajas. No publicar datos privados ni claves. Crear campañas de prueba antes de habilitar envío real. No usar Gmail personal como correo masivo.
