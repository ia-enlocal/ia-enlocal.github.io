# Contingut de les guies. id = nom de la portada (img/guias/<id>.webp) i de la carpeta. n: 1 fàcil, 2 amb calma, 3 difícil.
# Cada pas: t títol, x text, a [(botó, enllaç)], c [(etiqueta, text per copiar)], h ajuda si no surt.
HA = ("Instalar Home Assistant", "https://www.home-assistant.io/installation/")
OLL = ("Descargar Ollama", "https://ollama.com/download")
DOC = ("Descargar Docker", "https://docs.docker.com/get-started/get-docker/")
P_HA = {"t": "Ten Home Assistant en marcha", "x": "Es el programa gratis que controla la casa. Tiene que estar encendido en un aparato de tu casa.\n¿Ya lo tienes? Pasa al siguiente paso.", "a": [HA], "h": "En la página oficial, elige el aparato donde lo vas a poner y sigue sus pasos. Es la parte más larga: hazla con calma y vuelve aquí. Esta página recuerda por dónde ibas."}
P_OLL = {"t": "Instala Ollama", "x": "Es el programa gratis que hace funcionar la IA dentro de tu ordenador. Descárgalo, instálalo y ábrelo una vez.", "a": [OLL], "h": "En Mac necesitas macOS Sonoma (14) o más nuevo. En Windows, Windows 10 22H2 o más nuevo."}
P_DOC = {"t": "Instala Docker", "x": "Es un programa que instala otros programas ya preparados. Elige tu sistema, instálalo y déjalo abierto.", "a": [DOC], "h": "En Windows y Mac se llama Docker Desktop. Si te pide reiniciar, reinicia y ábrelo otra vez."}
P_IMM = [
 {"t": "Crea una carpeta para Immich", "x": "Crea una carpeta nueva llamada immich-app y guarda dentro estos dos archivos.\nEl segundo se llama example.env: cámbiale el nombre a .env (con el punto delante y nada más).", "a": [("Archivo 1: docker-compose.yml", "https://github.com/immich-app/immich/releases/latest/download/docker-compose.yml"), ("Archivo 2: example.env", "https://github.com/immich-app/immich/releases/latest/download/example.env")], "h": "En Windows, activa «Extensiones de nombre de archivo» en el menú Ver del Explorador. Así ves si el archivo se ha quedado como .env.txt por error."},
 {"t": "Elige dónde se guardan las fotos", "x": "Abre el archivo .env con el Bloc de notas.\nEn UPLOAD_LOCATION escribe la carpeta donde quieres guardar las fotos, en un disco con sitio.\nEn DB_PASSWORD pon una contraseña tuya, solo con letras y números. Guarda el archivo."},
 {"t": "Enciende Immich", "x": "Abre una terminal dentro de la carpeta immich-app, pega esto y pulsa Intro.", "c": [("Encender Immich", "docker compose up -d")], "h": "En Windows: abre la carpeta, haz clic en la barra de la dirección, escribe powershell y pulsa Intro. Si dice que no encuentra Docker, abre Docker Desktop y espera a que arranque."},
 {"t": "Crea tu usuario", "x": "Abre esta dirección en el navegador del mismo ordenador y pulsa «Getting Started». El primer usuario es el administrador.", "c": [("Dirección de Immich", "http://localhost:2283")], "h": "La primera vez tarda un poco en arrancar. Espera unos minutos y recarga la página."}]
P_FRI = [
 {"t": "Prepara la carpeta de Frigate", "x": "En el ordenador con Linux y Docker, abre la terminal y pega esto. Crea las carpetas y el archivo de configuración vacío.", "c": [("Crear las carpetas", "mkdir frigate && cd frigate && mkdir storage config && touch docker-compose.yml")]},
 {"t": "Pega la configuración", "x": "Abre el archivo docker-compose.yml, pega esto dentro y guarda.", "c": [("Abrir el archivo", "nano docker-compose.yml"), ("Contenido de docker-compose.yml", """services:
  frigate:
    container_name: frigate
    restart: unless-stopped
    stop_grace_period: 30s
    image: ghcr.io/blakeblackshear/frigate:stable
    volumes:
      - ./config:/config
      - ./storage:/media/frigate
      - type: tmpfs
        target: /tmp/cache
        tmpfs:
          size: 1000000000
    ports:
      - "8971:8971"
      - "8554:8554"
""")], "h": "En nano se guarda con Ctrl + O, Intro, y se sale con Ctrl + X. Esta configuración es para ordenadores normales (amd64). Para otros equipos, mira la guía oficial."},
 {"t": "Enciende Frigate", "x": "Pega el primer comando. Después, el segundo te enseña el usuario y la contraseña: apúntalos.", "c": [("Encender Frigate", "docker compose up -d"), ("Ver el usuario y la contraseña", "docker logs frigate")]}]

GUIAS = [
{"id": "ipad", "ap": "casa", "n": 2, "reel": "DhYQ7fQhny7", "t": "Tu iPad viejo, mando de la casa", "d": "Cuélgalo en la pared y controla luces, música y cámaras desde una sola pantalla.",
 "req": ["Un iPad con iPadOS 16.4 o más nuevo (desde el iPad de 2017)", "Home Assistant en casa, gratis", "Luces, tele o cámaras compatibles"], "of": "https://companion.home-assistant.io/docs/integrations/ios-kiosk-mode",
 "pasos": [
  {"t": "Mira si tu iPad sirve", "x": "En el iPad, abre Ajustes, General, Información. Mira el número de «Versión de iPadOS»: tiene que ser 16.4 o más.", "h": "Si tienes un número menor, entra en Ajustes, General, Actualización de software. Si no te ofrece nada, ese iPad no puede con esta guía."},
  P_HA,
  {"t": "Instala la app en el iPad", "x": "Es la app oficial de Home Assistant y es gratis. Ábrela con el iPad en la misma wifi y entra con tu usuario.", "a": [("App oficial en la App Store", "https://apps.apple.com/es/app/home-assistant/id1099568401")]},
  {"t": "Activa el modo quiosco", "x": "Dentro de la app: Settings, Companion app, Kiosk mode. Activa «Enabled».\nActiva también «Keep screen on», para que la pantalla no se apague.", "h": "Si no ves «Kiosk mode», actualiza la app desde la App Store."},
  {"t": "Que nadie te lo cambie", "x": "En la misma pantalla activa «Authentication»: los ajustes solo se abren con tu huella o tu código.\nPara que no se pueda salir de la app, usa el Acceso Guiado del iPad.", "a": [("Cómo usar el Acceso Guiado", "https://support.apple.com/es-es/111795")]}],
 "fin": "Tu iPad ya es el mando de la casa. Pruébalo: toca una luz y mira si se enciende."},

{"id": "cerebro", "ap": "pc", "n": 1, "t": "Tu primera IA local", "d": "Una IA dentro de tu ordenador: gratis, sin cuenta y sin internet después de descargarla.",
 "req": ["Windows 10 u 11, Mac con Sonoma (14) o Linux", "Unos 3 GB libres para empezar"], "of": "https://docs.ollama.com",
 "pasos": [P_OLL,
  {"t": "Descarga tu primera IA", "x": "En Windows abre PowerShell. En Mac, la app Terminal. Pega esto y pulsa Intro.\nLa primera vez descarga 2,7 GB.", "c": [("Descargar y abrir la IA", "ollama run qwen3.5:2b")], "h": "Si dice que no conoce «ollama», cierra la ventana, abre Ollama una vez y vuelve a probar en una ventana nueva."},
  {"t": "Hazle una pregunta", "x": "Escribe debajo y pulsa Intro. Prueba con esto.", "c": [("Pregunta de prueba", "Explícame en tres frases qué es una IA local")]},
  {"t": "Quita el wifi", "x": "Apaga el wifi y pregúntale otra cosa. Si contesta, la IA vive en tu ordenador.\nPara salir, escribe /bye", "h": "Si no contesta, mira que el modelo que has elegido no ponga «cloud»: esos van por internet."}],
 "fin": "Ya tienes una IA tuya. Repasa siempre los datos importantes: un modelo pequeño se equivoca."},

{"id": "movil", "ap": "movil", "n": 1, "reel": "DhVowc-BVyv", "t": "IA en el móvil, sin conexión", "d": "Una IA dentro del teléfono que contesta en modo avión.",
 "req": ["iPhone con iOS 17 o Android 12, o más nuevo", "Wifi para la primera descarga"], "of": "https://github.com/google-ai-edge/gallery",
 "pasos": [
  {"t": "Instala la app", "x": "Se llama AI Edge Gallery, es de Google y es gratis. Pulsa el botón de tu móvil.", "a": [("iPhone", "https://apps.apple.com/es/app/google-ai-edge-gallery/id6749645337"), ("Android", "https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery")]},
  {"t": "Descarga un modelo", "x": "Con wifi, abre la app, entra en el chat de IA y elige un modelo. Empieza por el más pequeño de la lista.", "h": "Si la app se cierra o va muy lenta, prueba un modelo más pequeño. Cuanto más nuevo es el móvil, mejor va."},
  {"t": "Pon el modo avión y pregunta", "x": "Activa el modo avión y escríbele algo. Si contesta, la IA está dentro de tu móvil."}],
 "fin": "Ya llevas una IA en el bolsillo, incluso sin cobertura."},

{"id": "macbook", "ap": "pc", "n": 1, "reel": "DhdahhyMI2J", "t": "Una IA en tu MacBook viejo", "d": "Correos, resúmenes y exámenes, sin internet y sin pagar.",
 "req": ["macOS Sonoma (14) o más nuevo", "Unos 3 GB libres"], "of": "https://docs.ollama.com/macos", "ojo": "lo he probado en un PC sin usar la tarjeta gráfica, aún no en un MacBook. En un portátil viejo contesta despacio.",
 "pasos": [
  {"t": "Mira tu macOS", "x": "Pulsa el menú de la manzana y «Acerca de este Mac». Necesitas Sonoma (14) o más nuevo. Suele llegar a los MacBook Air y Pro de 2018 en adelante.", "h": "Si tienes una versión anterior, entra en Ajustes, General, Actualización de software."},
  {"t": "Instala Ollama", "x": "Descárgalo, arrástralo a Aplicaciones y ábrelo una vez. Si te pide permiso, acéptalo.", "a": [OLL]},
  {"t": "Descarga la IA", "x": "Abre la app Terminal, pega esto y pulsa Intro. La primera vez descarga 2,7 GB.", "c": [("Descargar y abrir la IA", "ollama run qwen3.5:2b")]},
  {"t": "Ponla a trabajar", "x": "Copia una de estas y pega tu texto detrás. Para salir, escribe /bye", "c": [("Arreglar un correo", "Reescribe este correo para que suene educado: "), ("Resumir", "Resume en tres puntos cortos: "), ("Estudiar", "Hazme tres preguntas de examen con su respuesta sobre este texto: ")]}],
 "fin": "Tu MacBook viejo vuelve a trabajar. Repasa siempre fechas y cantidades: a veces las cambia."},

{"id": "tablet", "ap": "casa", "n": 2, "reel": "DhOMhgFpEJR", "t": "Tu tablet vieja, asistente de casa", "d": "Una tablet Android que muestra tu casa y responde a tu voz.",
 "req": ["Una tablet con Android 7 o más nuevo", "Home Assistant en casa, gratis"], "of": "https://kiosksatellite.com/docs/",
 "pasos": [P_HA,
  {"t": "Crea una llave para la tablet", "x": "En Home Assistant, pulsa tu perfil, Seguridad, y al final «Tokens de acceso de larga duración». Crea uno y guárdalo: solo se ve una vez.", "h": "Un token es como una contraseña. No lo compartas ni lo enseñes en una foto."},
  {"t": "Instala Kiosk Satellite", "x": "Abre esta página desde la tablet, descarga la app y ábrela. Si Android pregunta, permite instalar desde ese sitio.\n¿Dudas con la versión? Elige «Universal».", "a": [("Descarga oficial", "https://kiosksatellite.com/download/")]},
  {"t": "Conéctala con tu casa", "x": "Abre la app y sigue el asistente: dirección de Home Assistant, la llave que has creado y la pantalla que quieres ver."},
  {"t": "Activa la voz", "x": "Deja encendido «Voice Satellite» en el asistente. Luego, en Home Assistant, entra en Ajustes, Dispositivos y servicios, y añade la tablet: aparece como descubierta.", "a": [("Ayuda oficial con la voz", "https://kiosksatellite.com/docs/voice-satellite/")]}],
 "fin": "Tu tablet ya forma parte de la casa. Pídele que encienda una luz."},

{"id": "camara", "ap": "casa", "n": 3, "reel": "DhDqnPuTAYo", "t": "Una cámara que entiende lo que ve", "d": "Tu cámara distingue personas, coches y animales, y todo se queda en tu casa.",
 "req": ["Un ordenador encendido en casa, mejor con Linux", "Una cámara IP con dirección RTSP"], "of": "https://docs.frigate.video/guides/getting_started/", "ojo": "graba solo tu casa. No apuntes a la calle ni a los vecinos, y avisa a quien viva contigo.",
 "pasos": [{**P_DOC, "x": "En el ordenador con Linux, instala Docker Engine siguiendo su página oficial."}, *P_FRI,
  {"t": "Añade tu cámara", "x": "Desde otro ordenador de casa, abre https:// seguido de la IP del ordenador y :8971. Entra con el usuario y la contraseña.\nEn los ajustes, busca «Camera management» y añade tu cámara.", "a": [("Ayuda oficial con cámaras", "https://docs.frigate.video/frigate/camera_setup")], "h": "El navegador avisa de que el certificado no es conocido: es normal, porque es tu propio ordenador. La dirección RTSP de tu cámara suele estar en su manual o en su app."}],
 "fin": "Tu cámara ya entiende lo que ve. No la abras a internet sin una VPN."},

{"id": "codigo", "ap": "pc", "n": 2, "reel": "DhXuqWRn-IT", "t": "Programar con una IA local", "d": "Usa Claude Code con una IA que funciona en tu propio ordenador.",
 "req": ["Un PC potente: la IA pequeña ocupa 6,6 GB y la grande 37 GB", "Windows, Mac o Linux"], "of": "https://docs.ollama.com/integrations/claude-code", "ojo": "empieza en una carpeta de prueba y lee cada permiso antes de aceptarlo. Anthropic no da soporte a este uso.",
 "pasos": [P_OLL,
  {"t": "Sube la memoria de la conversación", "x": "En los ajustes de Ollama, pon «Context length» en 64k. No te saltes este paso: sin él sale el error 400."},
  {"t": "Instala Claude Code", "x": "Sigue la página oficial. No hace falta cuenta: cuando pregunte, elige «No thanks, I'll use Ollama locally».", "a": [("Instalar Claude Code", "https://code.claude.com/docs/en/setup")]},
  {"t": "Ábrelo con tu IA", "x": "En la terminal, entra en una carpeta de prueba y pega esto.\nElige qwen3.5:9b (6,6 GB) o qwen4 (37 GB, para un PC potente).", "c": [("Abrir Claude Code con Ollama", "ollama launch claude")], "h": "Si el modelo pone «cloud», va por internet y se puede pagar. Elige uno que no lo ponga."},
  {"t": "Pídele algo pequeño", "x": "Prueba con esto y mira qué archivo crea.", "c": [("Primera prueba", "Crea una página web sencilla con un botón que cuente los clics")]}],
 "fin": "Ya programas con una IA en tu ordenador. La pequeña falla más: pídele cosas cortas."},

{"id": "voz", "ap": "casa", "n": 2, "reel": "DhcygOlCcNo", "t": "Habla con tu iPad viejo", "d": "Dile una frase y controla tu casa, sin tocar la pantalla.",
 "req": ["iPadOS 16.4 o más nuevo", "Home Assistant en casa con la app en el iPad"], "of": "https://www.home-assistant.io/voice_control/apple/", "ojo": "no está probado en todos los iPad. Es más lento que tocar la pantalla y a veces salta solo.",
 "pasos": [P_HA,
  {"t": "Prepara el asistente de voz", "x": "Home Assistant tiene su propio asistente, Assist. Esta guía oficial explica cómo hacer que tu voz se quede en casa.", "a": [("Voz local, guía oficial", "https://www.home-assistant.io/voice_control/voice_remote_local_assistant/")]},
  {"t": "Crea el atajo", "x": "En el iPad abre la app Atajos y crea uno nuevo. Busca «Home Assistant», elige «Assist in app» y pulsa OK."},
  {"t": "Actívalo con tu voz", "x": "Abre Ajustes, Accesibilidad, Control por voz, y actívalo.\nCrea un comando nuevo, escribe tu frase, por ejemplo «oye, casa», y elige el atajo que has creado.", "h": "Elige una frase que no digas nunca hablando normal. Así no salta sola."}],
 "fin": "Di tu frase y pide algo: «enciende la luz del salón»."},

{"id": "servidor", "ap": "movil", "n": 2, "reel": "Dg4Mit2A8nx", "t": "Tu móvil viejo como servidor", "d": "Guarda archivos, fotos y películas en ese Android del cajón.",
 "req": ["Un móvil con Android 8 o más nuevo, mejor de 64 bits", "La batería en buen estado y el cargador"], "of": "https://github.com/sudiptacmd/homedroid", "ojo": "no uses un móvil con la batería hinchada o dañada. Ponlo en un sitio ventilado.",
 "pasos": [
  {"t": "Descarga Homedroid", "x": "Desde el móvil viejo, abre la página oficial y descarga el archivo que termina en arm64-v8a.apk. Sirve para la mayoría de móviles.\n¿Dudas? Elige el «universal».", "a": [("Descargas oficiales", "https://github.com/sudiptacmd/homedroid/releases")], "h": "Si sale «problema al analizar el paquete», el móvil tiene un Android demasiado antiguo."},
  {"t": "Instálalo y enciéndelo", "x": "Abre el archivo y permite la instalación. Dentro de la app pulsa «Start server».\nApunta la dirección que aparece. La contraseña está en «Dashboard login»."},
  {"t": "Que no se apague solo", "x": "En la app: Settings, Battery settings, y permite que funcione siempre.\nEn un Samsung, añádelo también a las apps que nunca se suspenden."},
  {"t": "Abre el panel desde tu ordenador", "x": "En la misma wifi, escribe la dirección en el navegador y entra con la contraseña.\nElige qué quieres instalar: archivos, fotos o películas.", "h": "Si no abre, comprueba que los dos aparatos están en la misma wifi y que la dirección está completa, con el :8800 del final."}],
 "fin": "Tu móvil viejo ya es un servidor. Úsalo solo dentro de tu wifi o con Tailscale."},

{"id": "pendrive", "ap": "pc", "n": 1, "reel": "DhGPYRSHRSi", "t": "Una IA dentro de un pendrive", "d": "Un solo archivo que abres en tu ordenador y ya tienes una IA.",
 "req": ["Un pendrive con 2 GB libres o más", "Windows, Mac o Linux"], "of": "https://github.com/mozilla-ai/llamafile",
 "pasos": [
  {"t": "Descarga la IA en el pendrive", "x": "Se llama llamafile y es de Mozilla. Este archivo ocupa 1,77 GB: guárdalo en el pendrive.", "a": [("Descargar la IA (1,77 GB)", "https://huggingface.co/mozilla-ai/llamafile_0.10/resolve/main/Qwen3.5-0.8B-Q8_0.llamafile")]},
  {"t": "Prepara el archivo", "x": "En Windows: cámbiale el nombre y añade .exe al final.\nEn Mac o Linux: abre la terminal en el pendrive y pega esto.", "c": [("Solo en Mac o Linux", "chmod +x Qwen3.5-0.8B-Q8_0.llamafile")], "h": "En Windows, activa «Extensiones de nombre de archivo» en el menú Ver del Explorador. Si no, el nombre puede quedar mal."},
  {"t": "Ábrelo", "x": "En Windows: doble clic. En Mac o Linux: pega el comando.\nSe abre una ventana donde ya puedes escribirle.", "c": [("Solo en Mac o Linux", "./Qwen3.5-0.8B-Q8_0.llamafile")], "h": "Desde un pendrive tarda en arrancar. Si va muy lento, copia el archivo al ordenador. En los Mac nuevos hacen falta las herramientas Xcode Command Line Tools."},
  {"t": "Úsalo en el navegador", "x": "Con la ventana abierta, pega esta dirección en el navegador y tendrás un chat más cómodo.\nPara cerrar la IA, vuelve a la ventana y pulsa Ctrl + C.", "c": [("Dirección del chat", "http://localhost:8080")]}],
 "fin": "Llevas una IA en el pendrive. Es pequeña: va bien para cosas sencillas."},

{"id": "fotos", "ap": "pc", "n": 2, "reel": "DhI0J7Ph610", "t": "Tus fotos en tu portátil viejo", "d": "Tu propio Google Fotos: gratis y dentro de casa.",
 "req": ["Un ordenador encendido en casa, con 6 GB de memoria o más", "Sitio en el disco para tus fotos"], "of": "https://docs.immich.app/overview/quick-start", "ojo": "no borres las fotos del móvil hasta tener otra copia en un disco aparte.",
 "pasos": [P_DOC, *P_IMM,
  {"t": "Conecta el móvil", "x": "Instala la app Immich desde la App Store o Google Play. Como dirección, escribe http:// seguido de la IP del ordenador y :2283.\nEmpieza copiando un solo álbum, para probar.", "a": [("Guía oficial con la app", "https://docs.immich.app/overview/quick-start")], "h": "El móvil y el ordenador tienen que estar en la misma wifi. En Windows, la IP sale al escribir ipconfig en PowerShell: es la «Dirección IPv4»."}],
 "fin": "Ya tienes tu propio Google Fotos. Haz una segunda copia en otro disco."},

{"id": "ultron", "ap": "pc", "n": 3, "reel": "DhQwSL9BDq5", "t": "Un asistente de voz para tu PC", "d": "Dices «Ultron», le pides algo y te contesta con voz.",
 "req": ["Windows 10 u 11 y un micrófono", "Ganas de usar la terminal"], "of": "https://github.com/codeWithNitish01/OpenUltron", "ojo": "en el PC entiende inglés, hindi y portugués de Brasil. El español, por ahora, solo está en la versión de prueba para móvil Android.",
 "pasos": [
  {"t": "Instala las herramientas", "x": "Necesitas cuatro programas gratis. Instálalos uno a uno con las opciones que vienen marcadas.", "a": [("1. Git", "https://git-scm.com/downloads"), ("2. uv", "https://docs.astral.sh/uv/getting-started/installation/"), ("3. Node.js (22.22 o más)", "https://nodejs.org/en/download"), ("4. Ollama", "https://ollama.com/download")]},
  {"t": "Descarga Ultron", "x": "Abre el «Símbolo del sistema» de Windows (cmd). Pega estos comandos de uno en uno y espera a que cada uno termine.", "c": [("1. Descargar", "git clone https://github.com/codeWithNitish01/OpenUltron.git"), ("2. Entrar en la carpeta", "cd OpenUltron")]},
  {"t": "Instala sus piezas", "x": "En la misma ventana. El primero tarda bastante.", "c": [("1. Piezas de voz y escritorio", "uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser"), ("2. La pantalla", "cd frontend && npx -y npm@11.19.0 ci && cd .."), ("3. La IA local", "ollama pull qwen3.5:2b"), ("4. Configurar", "uv run ultron init --engine ollama --no-download --no-analytics --force")], "h": "Si un comando «no se reconoce», cierra la ventana, ábrela otra vez, escribe cd OpenUltron y repite. Para buscar el fallo: uv run ultron doctor"},
  {"t": "Enciéndelo", "x": "Abre la carpeta OpenUltron y haz doble clic en «Start Ultron.cmd». Después dile esto, en inglés.", "c": [("Primera frase", "Ultron, what's the weather?")], "a": [("Versión para Android", "https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/getting-started/android.md")]}],
 "fin": "Ya tienes un asistente en el PC. Si usa el ratón por ti, puedes pararlo pulsando Esc dos veces."},

{"id": "asistente", "ap": "casa", "n": 3, "reel": "Dg8BOBinbXV", "t": "Otra vida para tu Echo Dot", "d": "Un Echo antiguo que habla con tu casa, y no con Amazon.",
 "req": ["Un Echo de los modelos compatibles", "Home Assistant en casa, gratis", "Experiencia: esto es para manitas"], "of": "https://github.com/Gamer92000/echo-dot-assist", "ojo": "el Echo puede quedar inservible y no hay garantía. El propio autor avisa de que el proyecto no está revisado. Hazlo solo con un Echo que no te importe perder.",
 "pasos": [
  {"t": "Mira qué modelo tienes", "x": "Busca el código pequeño en la base del Echo, por ejemplo RS03QR (Echo Dot 2). Compáralo con la lista oficial.", "a": [("Modelos compatibles", "https://github.com/Gamer92000/echo-dot-assist/blob/main/devices/MODELS.md")], "h": "Si tu modelo no está en la lista, para aquí. Los Echo Dot 3 con reloj, por ejemplo, no sirven."},
  {"t": "Decide si te compensa", "x": "Algunos modelos solo necesitan un cable micro-USB, como el Echo Dot 2. Otros hay que abrirlos o soldar, como el Echo 2.\nSi tienes dudas, mejor empieza por la guía de la tablet: es mucho más fácil."},
  P_HA,
  {"t": "Sigue la página de tu modelo", "x": "Cada Echo tiene sus propios pasos y necesita una versión exacta del sistema. Léelos enteros antes de tocar nada.", "a": [("Abrir el proyecto oficial", "https://github.com/Gamer92000/echo-dot-assist")]}],
 "fin": "Si has llegado hasta aquí, tu Echo ya trabaja solo para ti. Cuéntame qué modelo era."},

{"id": "panel", "ap": "movil", "n": 2, "reel": "DhLY8qcIP5s", "t": "Tu móvil viejo como panel del PC", "d": "Temperaturas, música y botones de tu ordenador, siempre a la vista.",
 "req": ["Un móvil con Android 5 o más nuevo, mejor 6", "Un ordenador con Windows, Mac o Linux"], "of": "https://github.com/ersinkoc/phonebox", "ojo": "descárgalo solo con los botones de esta guía. Existe una web falsa con un PhoneBox modificado.",
 "pasos": [
  {"t": "Instala PhoneBox en el ordenador", "x": "Abre la descarga oficial. En «Assets», elige el archivo que termina en win-x64-setup.exe y ejecútalo.\nDeja marcado «Start PhoneBox now».", "a": [("Descarga oficial", "https://github.com/ersinkoc/phonebox/releases/latest")], "h": "Windows puede avisar porque el programa aún no está firmado. Si lo has bajado de este enlace, pulsa «Más información» y «Ejecutar de todas formas»."},
  {"t": "Instala la app en el móvil", "x": "Abre la misma página desde el móvil viejo, descarga el archivo .apk e instálalo.", "a": [("Descarga oficial", "https://github.com/ersinkoc/phonebox/releases/latest")]},
  {"t": "Conéctalos por wifi", "x": "En el ordenador, haz doble clic en el icono de PhoneBox, junto al reloj.\nEn General, Wi-Fi & Tailscale, activa la conexión sin cable. Pulsa «Save» y luego «Restart to apply».\nElige «Pair a phone over Wi-Fi» y escanea el código con el móvil.", "h": "Los dos tienen que estar en la misma wifi. Comprueba que el código de confirmación es igual en las dos pantallas."},
  {"t": "Elige tu panel", "x": "En «Pages», escoge una plantilla, mueve lo que quieras y pulsa «Save»."}],
 "fin": "Tu móvil viejo ya es el panel del PC. Apóyalo al lado de la pantalla."},

{"id": "strata", "ap": "pc", "n": 2, "reel": "DhTVIKcBE4U", "t": "Un modelo gigante en tu PC", "d": "Una IA de las grandes funcionando en tu ordenador de casa.",
 "req": ["Una tarjeta gráfica compatible o un Mac con chip M1 o más nuevo", "Mucho espacio libre en el disco"], "of": "https://github.com/Niko1221/Strata",
 "pasos": [
  {"t": "Mira si tu equipo sirve", "x": "Funciona con tarjetas NVIDIA GTX 10 y RTX, muchas AMD Radeon RX, algunas Intel Arc y los Mac con chip M1 o más nuevo.", "a": [("Lista oficial de equipos", "https://github.com/Niko1221/Strata/blob/main/docs/INSTALL.md")], "h": "En Windows, pulsa Ctrl + Mayús + Esc, entra en Rendimiento y mira el nombre de la GPU."},
  {"t": "Instala Strata", "x": "Descarga el archivo de tu sistema: .exe para Windows, .dmg para Mac o .AppImage para Linux.\nLa primera vez que lo abres descarga lo que necesita tu tarjeta.", "a": [("Descarga oficial", "https://github.com/Niko1221/Strata/releases/latest")]},
  {"t": "Elige un modelo", "x": "Mira cuánto ocupa antes de descargarlo. Empieza por uno pequeño para comprobar que todo funciona. Después prueba con el grande."},
  {"t": "Pregúntale algo", "x": "Escríbele en el chat. Con poca memoria, un modelo gigante contesta muy despacio: es normal."}],
 "fin": "Tienes una IA de las grandes en casa."},

{"id": "apagon", "ap": "pc", "n": 2, "t": "Prepárate para un día sin internet", "d": "Enciclopedia, mapas y una IA guardados en tu ordenador.",
 "req": ["Un ordenador con Ubuntu o Debian y 4 GB de memoria", "Al menos 5 GB libres; con la IA, unos 25 GB y un equipo más potente"], "of": "https://github.com/Crosstalk-Solutions/project-nomad", "ojo": "no trae contraseña. Úsalo solo en tu red de casa y no lo abras nunca a internet.",
 "pasos": [
  {"t": "Prepara el ordenador", "x": "Lo recomendado es Ubuntu. ¿Tienes Windows? También hay un camino, con WSL2.", "a": [("Guía con Ubuntu", "https://www.projectnomad.us/install"), ("Guía con Windows", "https://www.projectnomad.us/install/wsl2")]},
  {"t": "Instala Project NOMAD", "x": "Abre la terminal de Ubuntu, pega esto y pulsa Intro. Te pedirá tu contraseña.", "c": [("Instalar", "sudo apt-get update && sudo apt-get install -y curl && curl -fsSL https://raw.githubusercontent.com/Crosstalk-Solutions/project-nomad/refs/heads/main/install/install_nomad.sh -o install_nomad.sh && sudo bash install_nomad.sh")], "h": "Mientras escribes la contraseña no se ve nada en la pantalla: es normal. Escríbela y pulsa Intro."},
  {"t": "Ábrelo en el navegador", "x": "En el mismo ordenador, abre esta dirección.", "c": [("Dirección de NOMAD", "http://localhost:8080")]},
  {"t": "Descarga lo que quieras guardar", "x": "Hazlo ahora, mientras hay internet: enciclopedia, mapas y, si tu equipo puede, la IA. Mira cuánto ocupa cada cosa."},
  {"t": "Haz la prueba", "x": "Apaga el wifi y abre la misma dirección. Si puedes leer un artículo, estás listo."}],
 "fin": "Ya tienes un internet de emergencia en casa. Recuerda que sin luz también necesitas batería."},

{"id": "vigilante", "ap": "movil", "n": 3, "t": "Tu móvil viejo como cámara con IA", "d": "No compres una cámara: ya tienes una en el cajón.",
 "req": ["Un iPhone con iOS 16 o un Android", "Un ordenador encendido en casa, mejor con Linux", "El móvil enchufado y con wifi"], "of": "https://docs.frigate.video/guides/getting_started/", "ojo": "graba solo tu casa y avisa a quien viva contigo. Por wifi se puede cortar a veces: no lo uses como única alarma.",
 "pasos": [
  {"t": "Convierte el móvil en cámara", "x": "Instala una de estas apps gratis (la de Android tiene anuncios).", "a": [("iPhone: OctoStream", "https://apps.apple.com/es/app/rtsp-rtmp-cam-octostream/id6474928937"), ("Android: IP Webcam", "https://play.google.com/store/apps/details?id=com.pas.webcam")]},
  {"t": "Ponlo en su sitio", "x": "Enchúfalo, conéctalo a la wifi y abre la app. Empieza a emitir y apunta la dirección que te enseña.", "h": "Busca un sitio ventilado. Si se calienta mucho, baja la calidad de vídeo en la app."},
  {**P_DOC, "x": "En el ordenador con Linux, instala Docker Engine siguiendo su página oficial."}, *P_FRI,
  {"t": "Añade el móvil a Frigate", "x": "Desde otro ordenador de casa, abre https:// seguido de la IP del ordenador y :8971. Entra con el usuario y la contraseña.\nEn los ajustes, busca «Camera management» y añade la dirección RTSP del móvil.", "a": [("Ayuda oficial con cámaras", "https://docs.frigate.video/frigate/camera_setup")], "h": "El navegador avisa de que el certificado no es conocido: es normal, porque es tu propio ordenador. La dirección tiene que empezar por rtsp://"}],
 "fin": "Tu móvil viejo ya vigila y entiende lo que ve."},

{"id": "bot", "ap": "movil", "n": 3, "t": "Un bot para tu WhatsApp", "d": "Que tu negocio conteste solo, por la vía oficial y sin que te bloqueen el número.",
 "precio": "Gratis para probar", "req": ["Un negocio: no sirve para bots de charla general", "Una cuenta de Meta y, mejor, un número nuevo", "Para el bot con IA: un servidor y algo de programación"], "of": "https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started", "ojo": "no uses apps no oficiales que conectan tu WhatsApp normal: te pueden bloquear el número.",
 "pasos": [
  {"t": "Empieza por lo fácil", "x": "La app WhatsApp Business es gratis y ya trae mensaje de bienvenida, de ausencia y respuestas rápidas.\nSi con eso te basta, ya has terminado.", "a": [("WhatsApp Business", "https://www.whatsapp.com/business/")]},
  {"t": "Crea tu app en Meta", "x": "Para un bot con IA, entra en la web de desarrolladores, crea una app y elige conectar con clientes por WhatsApp.", "a": [("Abrir Meta for Developers", "https://developers.facebook.com/apps/")]},
  {"t": "Manda el primer mensaje", "x": "Meta te da un número de prueba gratis. Pon tu móvil como destino y pulsa enviar. Cuando te llegue, la conexión funciona.", "a": [("Guía oficial de Meta", "https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started")]},
  {"t": "Conéctale la IA", "x": "Cada mensaje llega a tu servidor por un «webhook», que es como un timbre. Tu servidor se lo pasa a la IA y devuelve la respuesta.\nDale estas instrucciones para empezar.", "c": [("Instrucciones para la IA", "Eres el asistente de [mi negocio]. Contesta corto y amable. Usa solo los precios y productos de esta lista: [lista]. Si algo no está en la lista, di que lo consultas y pasa la conversación a una persona. Si el cliente pide hablar con una persona, pásalo enseguida.")]},
  {"t": "Cumple las normas", "x": "Deja siempre una salida a una persona.\nPuedes contestar libremente durante 24 horas desde el último mensaje del cliente. Después, solo con plantillas aprobadas por Meta.\nMira los precios actuales antes de usarlo de verdad."}],
 "fin": "Tu WhatsApp ya sabe contestar. Revisa las conversaciones los primeros días."},

{"id": "abuela", "ap": "casa", "n": 3, "t": "Una tablet con fotos para la abuela", "d": "Un marco de fotos que se actualiza solo con las de toda la familia.",
 "req": ["Una tablet vieja con navegador", "Un ordenador encendido en casa, mejor con 8 GB de memoria"], "of": "https://docs.immichkiosk.app/installation/", "ojo": "si la abuela vive en otra casa, usa una VPN como Tailscale. No abras el ordenador a internet.",
 "pasos": [P_DOC, *P_IMM,
  {"t": "Crea una llave para el marco", "x": "Sube unas fotos a Immich. Luego entra en los ajustes de tu cuenta, «API Keys», y crea una llave. Guárdala: solo se ve una vez."},
  {"t": "Prepara el marco de fotos", "x": "Crea otra carpeta, immich-kiosk, y guarda dentro el archivo 1. Dentro de ella crea la carpeta config y guarda ahí el archivo 2, con el nombre config.yaml.\nAbre config.yaml y rellena solo dos líneas: immich_url, con la dirección de Immich, e immich_api_key, con tu llave.", "a": [("Archivo 1: docker-compose.yaml", "https://raw.githubusercontent.com/damongolding/immich-kiosk/refs/heads/main/docker-compose.yaml"), ("Archivo 2: config.yaml", "https://raw.githubusercontent.com/damongolding/immich-kiosk/refs/heads/main/config.example.yaml")], "h": "Si el archivo se abre como texto en el navegador, pulsa Ctrl + S para guardarlo. En immich_url pon la IP del ordenador, no «localhost»."},
  {"t": "Enciende el marco", "x": "Abre una terminal en la carpeta immich-kiosk y pega esto.", "c": [("Encender el marco", "docker compose up -d")]},
  {"t": "Ponlo en la tablet", "x": "En el navegador de la tablet, abre http:// seguido de la IP del ordenador y :3000. Déjala enchufada y con la pantalla siempre encendida.", "h": "La tablet y el ordenador tienen que estar en la misma wifi."}],
 "fin": "La abuela ya ve las fotos nuevas sin tocar nada."},

{"id": "internet", "ap": "pc", "n": 1, "t": "Quita tus fotos de internet", "d": "Encuentra dónde sales y pide que te borren, con mensajes ya escritos.",
 "req": ["Un navegador, en el móvil o en el ordenador", "Una foto tuya"], "of": "https://www.aepd.es/derechos-y-deberes/conoce-tus-derechos/derecho-de-supresion-al-olvido", "ojo": "úsalo solo con tus fotos y tus datos, nunca con los de otra persona.",
 "pasos": [
  {"t": "Busca dónde sales", "x": "Copia esto en ChatGPT, con la búsqueda web activada. Cambia lo que está entre corchetes.", "c": [("Mensaje para ChatGPT", "Soy [nombre], de [ciudad], y he usado los apodos [apodos]. Busca en internet las páginas donde salgo yo y dame el enlace de cada una. Si dudas de que sea yo, dímelo.")], "a": [("Abrir ChatGPT", "https://chatgpt.com")]},
  {"t": "Busca con tu foto", "x": "Sube tu foto de perfil a Google Lens y mira en qué páginas aparece.", "a": [("Abrir Google Lens", "https://lens.google")]},
  {"t": "Encuentra a quién escribir", "x": "En la web donde sales, baja hasta el final y abre «Privacidad». Ahí está el correo para pedir que te borren."},
  {"t": "Pide que la quiten", "x": "Copia este correo, cambia lo que está entre corchetes y envíalo. Tienen un mes para contestar.", "c": [("Correo ya escrito", "Hola:\n\nSoy [nombre]. En esta página de su web aparece una foto mía: [enlace].\n\nSolicito que la eliminen, según el derecho de supresión del artículo 17 del RGPD. Les pido que me confirmen cuándo lo han hecho.\n\nGracias,\n[nombre]")]},
  {"t": "Si no te hacen caso", "x": "Puedes reclamar gratis ante la Agencia Española de Protección de Datos. Guarda el correo que enviaste.", "a": [("Tus derechos, AEPD", "https://www.aepd.es/derechos-y-deberes/conoce-tus-derechos/derecho-de-supresion-al-olvido")]}],
 "fin": "Ya sabes dónde sales y cómo pedir que te borren. Repítelo cada pocos meses."},
]
