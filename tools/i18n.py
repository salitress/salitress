"""Spanish for every string the graphics draw. Anything missing stays in English."""

ES = {
    # header
    "GITHUB ACTIVITY / LAST 22 WEEKS": "ACTIVIDAD EN GITHUB / 22 SEMANAS",
    "Adrián Salas Pérez. Sysadmin and junior pentester, eJPTv2. Red and blue team.":
        "Adrián Salas Pérez. Sysadmin y pentester junior, eJPTv2. Red y blue team.",

    # day / night
    "BY DAY / BLUE": "DE DÍA / BLUE",
    "BY DAY": "DE DÍA",
    "BY NIGHT / RED": "DE NOCHE / RED",
    "BY NIGHT": "DE NOCHE",
    "BROKEN ON PURPOSE": "ROTO A PROPÓSITO",
    "by day.": "de día.",
    "Breaking my own": "Rompiendo mi",
    "lab by night.": "lab de noche.",
    "Systems Administrator": "Administrador de Sistemas",
    "ICON Multimedia, Palencia. Since March 2026": "ICON Multimedia, Palencia. Desde marzo 2026",
    "production servers": "servidores en producción",
    "Windows Server roles": "roles de Windows Server",
    "Home lab": "Laboratorio en casa",
    "Proxmox, pfSense, VLANs, containers": "Proxmox, pfSense, VLANs, contenedores",
    "build the network, then attack it": "monto la red y luego la ataco",
    "eJPTv2 certified, 88 %": "eJPTv2 aprobado, 88 %",
    "CPTS in progress, Hack The Box": "CPTS en curso, Hack The Box",
    "every box ends up in my notes": "cada máquina acaba en mis apuntes",
    ("Sysadmin by day: Systems Administrator at ICON Multimedia in Palencia since March 2026, "
     "running production servers, Windows Server, VMware vSphere, Proxmox and pfSense. "
     "Breaking my own lab by night: a home lab on Proxmox and pfSense, eJPTv2 certified, CPTS in progress."):
        ("Sysadmin de día: Administrador de Sistemas en ICON Multimedia (Palencia) desde marzo de 2026, con "
         "servidores en producción, Windows Server, VMware vSphere, Proxmox y pfSense. Rompiendo mi lab de "
         "noche: laboratorio en casa con Proxmox y pfSense, eJPTv2 aprobado y CPTS en curso."),

    # palantir
    "RED TEAM / READ-ONLY": "RED TEAM / SOLO LECTURA",
    "<target>": "<objetivo>",
    "PORTS": "PUERTOS",
    "ENUMERATION": "ENUMERACIÓN",
    "KNOWN EXPLOITS": "EXPLOITS",
    "DEFAULT CREDS": "CREDS DEFECTO",
    "WEB FUZZING": "FUZZING WEB",
    "REPORT": "INFORME",
    "EXPLOITATION": "EXPLOTACIÓN",
    "IS YOUR CALL": "ES COSA TUYA",
    "one Python 3 file": "un fichero Python 3",
    "stdlib-only core": "núcleo solo stdlib",
    "every external tool optional": "herramientas externas opcionales",
    "HTML + Markdown report": "informe HTML + Markdown",
    ("palantir runs eleven read-only stages in one command: ping sweep, ports, enumeration, UDP, "
     "banners, per-protocol footprinting, known exploits, default credentials, web fuzzing, vhosts "
     "and report. Then it stops: exploitation is never automated."):
        ("palantir ejecuta once etapas de solo lectura con un comando: ping sweep, puertos, enumeración, UDP, "
         "banners, footprinting por protocolo, exploits conocidos, credenciales por defecto, fuzzing web, "
         "vhosts e informe. Ahí se detiene: la explotación nunca se automatiza."),

    # writeups
    "Hack The Box writeups": "Writeups de Hack The Box",
    "retired machines only, mostly Active Directory": "solo máquinas retiradas, casi todas Active Directory",
    "EASY": "FÁCIL",
    "MEDIUM": "MEDIA",
    "HARD": "DIFÍCIL",
    "STEPS": "PASOS",
    "Read them all": "Léelos todos",
    "{n} Hack The Box writeups, retired machines only: {names}. Read them on adriansalas.tech.":
        "{n} writeups de Hack The Box, solo máquinas retiradas: {names}. Léelos en adriansalas.tech.",

    # honeypot
    "BLUE TEAM / DETECTION": "BLUE TEAM / DETECCIÓN",
    "203.0.113.47   libssh client": "203.0.113.47   cliente libssh",
    "203.0.113.47   attempt 1": "203.0.113.47   intento 1",
    "203.0.113.47   attempt 2": "203.0.113.47   intento 2",
    "198.51.100.23  decoy shell": "198.51.100.23  shell señuelo",
    "alert sent": "alerta enviada",
    "ATTACKER": "ATACANTE",
    "ssh to port 22, from anywhere": "ssh al puerto 22, desde donde sea",
    "double NAT, isolated VLAN": "doble NAT, VLAN aislada",
    "decoy SSH, logs everything typed": "SSH señuelo, lo registra todo",
    "Filebeat + native ingest pipelines": "Filebeat + ingest pipelines nativos",
    "public dashboard": "dashboard público",
    "LIVE": "EN VIVO",
    "TELEGRAM BOT": "BOT TELEGRAM",
    "Python, real-time alert": "Python, alerta inmediata",
    "// simulated sample, RFC 5737 addresses. Real data: live dashboard":
        "// muestra simulada, direcciones RFC 5737. Datos reales: dashboard",
    "// simulated sample, RFC 5737 addresses": "// muestra simulada, direcciones RFC 5737",
    "cowrie: last {h} h": "cowrie: últimas {h} h",
    "CONNECTIONS": "CONEXIONES",
    "UNIQUE SOURCES": "ORÍGENES ÚNICOS",
    "LOGIN ATTEMPTS": "INTENTOS DE LOGIN",
    "TOP ORIGINS": "ORÍGENES PRINCIPALES",
    "MOST TRIED USERNAMES": "USUARIOS MÁS PROBADOS",
    "// real numbers from my honeypot, as of {when} UTC": "// datos reales de mi honeypot, a {when} UTC",
    "// real numbers, as of {when} UTC": "// datos reales, a {when} UTC",
    ("Honeypot SIEM: attackers reach a Cowrie SSH decoy through pfSense on an isolated VLAN. Filebeat and "
     "native ingest pipelines feed Elasticsearch, Kibana shows it on a public dashboard, and a Python "
     "bot sends real-time alerts to Telegram. The log shown is a simulated sample."):
        ("Honeypot SIEM: los atacantes llegan a un señuelo SSH con Cowrie a través de pfSense, en una VLAN "
         "aislada. Filebeat e ingest pipelines nativos alimentan Elasticsearch, Kibana lo muestra en un "
         "dashboard público y un bot en Python avisa por Telegram en tiempo real. El log es una muestra simulada."),
    ("Honeypot SIEM: attackers reach a Cowrie SSH decoy through pfSense on an isolated VLAN. Filebeat and "
     "native ingest pipelines feed Elasticsearch, Kibana shows it on a public dashboard, and a Python "
     "bot sends real-time alerts to Telegram. In the last {h} hours: {c} connections from {u} sources "
     "and {l} login attempts."):
        ("Honeypot SIEM: los atacantes llegan a un señuelo SSH con Cowrie a través de pfSense, en una VLAN "
         "aislada. Filebeat e ingest pipelines nativos alimentan Elasticsearch, Kibana lo muestra en un "
         "dashboard público y un bot en Python avisa por Telegram en tiempo real. En las últimas {h} horas: "
         "{c} conexiones desde {u} orígenes y {l} intentos de login."),

    # roadmap
    "VOCATIONAL DIPLOMAS": "FORMACIÓN PROFESIONAL",
    "OFFENSIVE SECURITY CERTS": "CERTIFICACIONES OFENSIVAS",
    "Systems & networks": "Sistemas y redes",
    "Network sysadmin": "Admin. sistemas",
    "88 % · Sep 2026": "88 % · sep. 2026",
    "in progress": "en curso",
    "next": "la siguiente",
    "after that": "después",
    "the long game": "a largo plazo",
    ("The road so far: SMR and ASIR vocational diplomas done, eJPTv2 passed with 88 % in September 2026, "
     "CPTS in progress, then CWES, OSCP and OSEP."):
        ("El camino hasta ahora: ciclos de SMR y ASIR terminados, eJPTv2 aprobado con un 88 % en septiembre "
         "de 2026, CPTS en curso y después CWES, OSCP y OSEP."),

    # footer
    "AVAILABLE": "DISPONIBLE",
    "Open to junior roles in pentesting or SOC": "Busco puesto junior en pentesting o SOC",
    "Open to junior roles": "Busco puesto junior",
    "in pentesting or SOC": "en pentesting o SOC",
    "SPAIN ON-SITE": "PRESENCIAL EN ESPAÑA",
    "REMOTE": "REMOTO",
    "SPANISH NATIVE": "ESPAÑOL NATIVO",
    "ENGLISH B2": "INGLÉS B2",
    "Open to junior roles in pentesting or SOC. On-site in Spain or remote. Spanish native, English B2.":
        "Busco puesto junior en pentesting o SOC. Presencial en España o en remoto. Español nativo, inglés B2.",
}
