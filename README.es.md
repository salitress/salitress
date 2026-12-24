<!-- ¿Curioso? Bien. La cabecera no es solo una imagen: ábrela como texto. -->
<p align="right"><a href="README.md">English</a> · <b>Español</b></p>

<p>
<a href="https://adriansalas.tech">
<picture>
<source media="(max-width: 600px)" srcset="./assets/es/header-mobile.svg">
<img src="./assets/es/header.svg" width="100%" alt="Adrián Salas Pérez. Sysadmin y pentester junior, eJPTv2. Red y blue team.">
</picture>
</a>
</p>

<p>
<a href="https://adriansalas.tech"><img src="./assets/btn-web.svg" height="40" alt="adriansalas.tech"></a>
&nbsp;
<a href="https://www.linkedin.com/in/adriansalastech/"><img src="./assets/btn-linkedin.svg" height="40" alt="LinkedIn"></a>
&nbsp;
<a href="mailto:adrian@adriansalas.tech"><img src="./assets/btn-email.svg" height="40" alt="adrian@adriansalas.tech"></a>
</p>

Soy Adrián, administrador de sistemas de Palencia, y me estoy abriendo camino en la seguridad ofensiva.
Me gano la vida manteniendo servidores en producción. En casa monto redes para atacarlas y ver por dónde ceden.

<p>
<picture>
<source media="(max-width: 600px)" srcset="./assets/es/daynight-mobile.svg">
<img src="./assets/es/daynight.svg" width="100%" alt="Sysadmin de día: Administrador de Sistemas en ICON Multimedia (Palencia) desde marzo de 2026, con servidores en producción, roles de Windows Server, VMware vSphere, Proxmox y pfSense con VLANs, firewall y NAT. Rompiendo mi lab de noche: laboratorio en casa con Proxmox y pfSense, eJPTv2 aprobado con un 88 % y CPTS en curso.">
</picture>
</p>

## Lo que he construido

### [palantir](https://github.com/salitress/palantir): reconocimiento que se detiene donde empieza la explotación

[![release](https://img.shields.io/github/v/release/salitress/palantir?style=flat&labelColor=17171A&color=FF4B3A)](https://github.com/salitress/palantir/releases)
[![selftest](https://img.shields.io/github/actions/workflow/status/salitress/palantir/selftest.yml?style=flat&labelColor=17171A&label=selftest)](https://github.com/salitress/palantir/actions/workflows/selftest.yml)
[![licencia](https://img.shields.io/github/license/salitress/palantir?style=flat&labelColor=17171A&color=F1EEE8&label=licencia)](https://github.com/salitress/palantir/blob/main/LICENSE)
[![stars](https://img.shields.io/github/stars/salitress/palantir?style=flat&labelColor=17171A&color=F1EEE8)](https://github.com/salitress/palantir/stargazers)

<p>
<a href="https://github.com/salitress/palantir">
<picture>
<source media="(max-width: 600px)" srcset="./assets/es/palantir-mobile.svg">
<img src="./assets/es/palantir.svg" width="100%" alt="Un comando, sudo ./palantir.py objetivo, ejecuta once etapas de solo lectura: ping sweep, puertos, enumeración, UDP, banners, footprinting por protocolo, exploits conocidos, credenciales por defecto, fuzzing web, vhosts e informe. Ahí se detiene: la explotación es cosa tuya.">
</picture>
</a>
</p>

Un escáner de reconocimiento sobre nmap para laboratorios y auditorías autorizadas (HTB, CPTS, OSCP).
Un solo comando lleva un objetivo desde el descubrimiento de puertos hasta un informe en HTML y Markdown, con footprinting por protocolo por el camino (SMB, LDAP, Kerberos, MSSQL, NFS, SNMP, web).

Todo lo que hace es de solo lectura. Nada se explota de forma automática: el siguiente paso queda como un comando listo para copiar.
Un único fichero en Python 3, con el núcleo solo sobre la librería estándar; cada herramienta externa es opcional y se omite si no está instalada.

### [Honeypot SIEM](https://adriansalas.tech/proyectos/honeypot/): atacantes reales, vistos en directo

[![dashboard](https://img.shields.io/website?url=https%3A%2F%2Fadriansalas.tech%2Fproyectos%2Fhoneypot%2Fdashboard%2F&label=dashboard&up_message=en%20vivo&down_message=ca%C3%ADdo&up_color=3DD68C&style=flat&labelColor=17171A)](https://adriansalas.tech/proyectos/honeypot/dashboard/)

<p>
<a href="https://adriansalas.tech/proyectos/honeypot/dashboard/">
<picture>
<source media="(max-width: 600px)" srcset="./assets/es/honeypot-mobile.svg">
<img src="./assets/es/honeypot.svg" width="100%" alt="Los atacantes llegan a un señuelo SSH con Cowrie a través de pfSense, en una VLAN aislada. Filebeat e ingest pipelines nativos alimentan Elasticsearch, Kibana lo muestra en un dashboard público y un bot en Python avisa por Telegram en tiempo real.">
</picture>
</a>
</p>

Un honeypot SSH con Cowrie que alimenta Elasticsearch mediante ingest pipelines nativos, con Kibana encima y un bot en Python que manda alertas a Telegram.
Corre en mi propio Proxmox y pfSense, y fue mi Proyecto de Fin de Ciclo de ASIR (2026).
El dashboard es público: **[mira quién está llamando ahora mismo](https://adriansalas.tech/proyectos/honeypot/dashboard/)**.

<!-- honeypot-map:start -->
<!-- honeypot-map:end -->

## Writeups

<p>
<a href="https://adriansalas.tech/writeups/">
<picture>
<source media="(max-width: 600px)" srcset="./assets/es/writeups-mobile.svg">
<img src="./assets/es/writeups.svg" width="100%" alt="Writeups de máquinas retiradas de Hack The Box, casi todas de Active Directory. Léelos en adriansalas.tech.">
</picture>
</a>
</p>

Máquinas que he resuelto y documentado paso a paso: qué encontré, qué probé y por qué funciona cada técnica, incluidos los caminos que se quedaron en nada.
Casi todas son de Active Directory, y solo publico máquinas retiradas, como piden las normas de Hack The Box.

<!-- writeups:start -->
[Curiosity](https://adriansalas.tech/writeups/thl-curiosity/) · [Voleur](https://adriansalas.tech/writeups/htb-voleur/) · [TombWatcher](https://adriansalas.tech/writeups/htb-tombwatcher/) · [Administrator](https://adriansalas.tech/writeups/htb-administrator/) · [DC02](https://adriansalas.tech/writeups/hmv-dc02/) · [Postman](https://adriansalas.tech/writeups/htb-postman/) · [Fluffy](https://adriansalas.tech/writeups/htb-fluffy/) · [Forest](https://adriansalas.tech/writeups/htb-forest/) · [Sauna](https://adriansalas.tech/writeups/htb-sauna/) · [Active](https://adriansalas.tech/writeups/htb-active/)
<!-- writeups:end -->

## En qué punto del camino estoy

<p>
<picture>
<source media="(max-width: 600px)" srcset="./assets/es/roadmap-mobile.svg">
<img src="./assets/es/roadmap.svg" width="100%" alt="Hecho: SMR (2022 a 2024), ASIR (2024 a 2026) y eJPTv2 de INE Security, aprobado con un 88 % en septiembre de 2026. En curso: CPTS de Hack The Box. Por delante: CWES de Hack The Box y después OSCP y OSEP de OffSec.">
</picture>
</p>

SMR y ASIR son los ciclos de Formación Profesional de Sistemas Microinformáticos y Redes y de Administración de Sistemas Informáticos en Red.
El eJPTv2 se puede comprobar: **[verifica la credencial en INE](https://certs.ine.com/36219b7f-5b0f-48eb-91b0-51d63b574463)**.

## Con qué trabajo

<p>
<img src="https://skillicons.dev/icons?i=linux,kali,windows,powershell,bash,py,docker,git,elasticsearch,nginx&theme=dark&perline=10" alt="Linux, Kali, Windows, PowerShell, Bash, Python, Docker, Git, Elasticsearch, nginx" height="42">
</p>

<table>
<tr><td><b>Sistemas</b></td><td><code>GNU/Linux</code> <code>Windows&nbsp;Server</code> <code>Proxmox&nbsp;VE</code> <code>VMware&nbsp;vSphere</code> <code>Docker</code></td></tr>
<tr><td><b>Redes</b></td><td><code>pfSense</code> <code>VLANs</code> <code>Cisco</code> <code>DNS&nbsp;y&nbsp;DHCP</code> <code>firewalls&nbsp;y&nbsp;ACLs</code></td></tr>
<tr><td><b>Ofensiva</b></td><td><code>nmap</code> <code>NetExec</code> <code>Impacket</code> <code>ffuf</code> <code>searchsploit</code> <code>Active&nbsp;Directory</code></td></tr>
<tr><td><b>Defensiva</b></td><td><code>Elastic&nbsp;Stack&nbsp;(SIEM)</code> <code>honeypots</code> <code>hardening</code></td></tr>
<tr><td><b>Código</b></td><td><code>Python</code> <code>Bash</code> <code>Git</code></td></tr>
</table>

## Cómo trabajo

<table>
<tr>
<td width="33%" valign="top">

**01 / Primero a mano**

Solo automatizo un paso cuando lo he hecho a mano las veces suficientes para saber qué debe hacer.

</td>
<td width="33%" valign="top">

**02 / Leer antes de ejecutar**

Si voy a depender de una herramienta, leo su código antes de fiarme de ella.

</td>
<td width="33%" valign="top">

**03 / Dejarlo por escrito**

Cada módulo que estudio y cada máquina que rompo acaba en mis apuntes.

</td>
</tr>
</table>

<p>
<a href="mailto:adrian@adriansalas.tech">
<picture>
<source media="(max-width: 600px)" srcset="./assets/es/footer-mobile.svg">
<img src="./assets/es/footer.svg" width="100%" alt="Disponible. Busco puesto junior en pentesting o SOC, presencial en España o en remoto. Español nativo, inglés B2.">
</picture>
</a>
</p>

La forma más rápida de contactar conmigo es [adrian@adriansalas.tech](mailto:adrian@adriansalas.tech).

<sub>PD: hay una flag escondida en algún rincón de este perfil. Si la encuentras, cuéntame cómo llegaste hasta ella.</sub>
