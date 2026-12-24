<!-- Curious? Good. The header is not just a picture: open it as text. -->
<p align="right"><b>English</b> · <a href="README.es.md">Español</a></p>

<p>
<a href="https://adriansalas.tech">
<picture>
<source media="(max-width: 600px)" srcset="./assets/header-mobile.svg">
<img src="./assets/header.svg" width="100%" alt="Adrián Salas Pérez. Sysadmin and junior pentester, eJPTv2. Red and blue team.">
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

I'm Adrián, a systems administrator from Palencia, Spain, working my way into offensive security.
I keep production servers running for a living. At home I build networks so I can attack them and see where they give way.

<p>
<picture>
<source media="(max-width: 600px)" srcset="./assets/daynight-mobile.svg">
<img src="./assets/daynight.svg" width="100%" alt="Sysadmin by day: Systems Administrator at ICON Multimedia in Palencia since March 2026, running production servers, Windows Server roles, VMware vSphere, Proxmox and pfSense with VLANs, firewalling and NAT. Breaking my own lab by night: a home lab on Proxmox and pfSense, eJPTv2 certified with 88 %, CPTS in progress.">
</picture>
</p>

## What I've built

### [palantir](https://github.com/salitress/palantir): recon that stops where exploitation starts

[![release](https://img.shields.io/github/v/release/salitress/palantir?style=flat&labelColor=17171A&color=FF4B3A)](https://github.com/salitress/palantir/releases)
[![selftest](https://img.shields.io/github/actions/workflow/status/salitress/palantir/selftest.yml?style=flat&labelColor=17171A&label=selftest)](https://github.com/salitress/palantir/actions/workflows/selftest.yml)
[![licence](https://img.shields.io/github/license/salitress/palantir?style=flat&labelColor=17171A&color=F1EEE8&label=licence)](https://github.com/salitress/palantir/blob/main/LICENSE)
[![stars](https://img.shields.io/github/stars/salitress/palantir?style=flat&labelColor=17171A&color=F1EEE8)](https://github.com/salitress/palantir/stargazers)

<p>
<a href="https://github.com/salitress/palantir">
<picture>
<source media="(max-width: 600px)" srcset="./assets/palantir-mobile.svg">
<img src="./assets/palantir.svg" width="100%" alt="One command, sudo ./palantir.py target, runs eleven read-only stages: ping sweep, ports, enumeration, UDP, banners, per-protocol footprinting, known exploits, default credentials, web fuzzing, vhosts and report. Then it stops: exploitation is your call.">
</picture>
</a>
</p>

An nmap-driven recon scanner for authorised labs and engagements (HTB, CPTS, OSCP).
One command takes a target from port discovery to an HTML and Markdown report, with per-protocol footprinting on the way (SMB, LDAP, Kerberos, MSSQL, NFS, SNMP, web).

Everything it does is read-only. Nothing is exploited automatically: each next step is left as a command ready to copy.
A single Python 3 file with a standard-library-only core; every external tool is optional and skipped if it's missing.

### [Honeypot SIEM](https://adriansalas.tech/proyectos/honeypot/): real attackers, watched live

[![dashboard](https://img.shields.io/website?url=https%3A%2F%2Fadriansalas.tech%2Fproyectos%2Fhoneypot%2Fdashboard%2F&label=dashboard&up_message=live&down_message=offline&up_color=3DD68C&style=flat&labelColor=17171A)](https://adriansalas.tech/proyectos/honeypot/dashboard/)

<p>
<a href="https://adriansalas.tech/proyectos/honeypot/dashboard/">
<picture>
<source media="(max-width: 600px)" srcset="./assets/honeypot-mobile.svg">
<img src="./assets/honeypot.svg" width="100%" alt="Attackers reach a Cowrie SSH decoy through pfSense on an isolated VLAN. Filebeat and native ingest pipelines feed Elasticsearch, Kibana shows it on a public dashboard, and a Python bot sends real-time alerts to Telegram.">
</picture>
</a>
</p>

A Cowrie SSH honeypot feeding Elasticsearch through native ingest pipelines, with Kibana on top and a Python bot that sends alerts to Telegram.
It runs on my own Proxmox and pfSense, and it was my final-year project for ASIR (2026).
The dashboard is public: **[see who is knocking right now](https://adriansalas.tech/proyectos/honeypot/dashboard/)**.

<!-- honeypot-map:start -->
<!-- honeypot-map:end -->

## Writeups

<p>
<a href="https://adriansalas.tech/writeups/">
<picture>
<source media="(max-width: 600px)" srcset="./assets/writeups-mobile.svg">
<img src="./assets/writeups.svg" width="100%" alt="Hack The Box writeups of retired machines, most of them Active Directory. Read them on adriansalas.tech.">
</picture>
</a>
</p>

Machines I solved and documented step by step: what I found, what I tried and why each technique works, dead ends included.
Almost all of them are Active Directory, and only retired machines, as Hack The Box's rules ask.

<!-- writeups:start -->
[Curiosity](https://adriansalas.tech/writeups/thl-curiosity/) · [Voleur](https://adriansalas.tech/writeups/htb-voleur/) · [TombWatcher](https://adriansalas.tech/writeups/htb-tombwatcher/) · [Administrator](https://adriansalas.tech/writeups/htb-administrator/) · [DC02](https://adriansalas.tech/writeups/hmv-dc02/) · [Postman](https://adriansalas.tech/writeups/htb-postman/) · [Fluffy](https://adriansalas.tech/writeups/htb-fluffy/) · [Forest](https://adriansalas.tech/writeups/htb-forest/) · [Sauna](https://adriansalas.tech/writeups/htb-sauna/) · [Active](https://adriansalas.tech/writeups/htb-active/)
<!-- writeups:end -->

## Where I am on the road

<p>
<picture>
<source media="(max-width: 600px)" srcset="./assets/roadmap-mobile.svg">
<img src="./assets/roadmap.svg" width="100%" alt="Done: SMR (2022 to 2024), ASIR (2024 to 2026) and eJPTv2 from INE Security, passed with 88 % in September 2026. In progress: CPTS from Hack The Box. Ahead: CWES from Hack The Box, then OSCP and OSEP from OffSec.">
</picture>
</p>

SMR and ASIR are Spain's vocational diplomas in microcomputer systems and network systems administration.
The eJPTv2 can be checked: **[verify the credential at INE](https://certs.ine.com/36219b7f-5b0f-48eb-91b0-51d63b574463)**.

## What I work with

<p>
<img src="https://skillicons.dev/icons?i=linux,kali,windows,powershell,bash,py,docker,git,elasticsearch,nginx&theme=dark&perline=10" alt="Linux, Kali, Windows, PowerShell, Bash, Python, Docker, Git, Elasticsearch, nginx" height="42">
</p>

<table>
<tr><td><b>Systems</b></td><td><code>GNU/Linux</code> <code>Windows&nbsp;Server</code> <code>Proxmox&nbsp;VE</code> <code>VMware&nbsp;vSphere</code> <code>Docker</code></td></tr>
<tr><td><b>Networks</b></td><td><code>pfSense</code> <code>VLANs</code> <code>Cisco</code> <code>DNS&nbsp;and&nbsp;DHCP</code> <code>firewalls&nbsp;and&nbsp;ACLs</code></td></tr>
<tr><td><b>Offence</b></td><td><code>nmap</code> <code>NetExec</code> <code>Impacket</code> <code>ffuf</code> <code>searchsploit</code> <code>Active&nbsp;Directory</code></td></tr>
<tr><td><b>Defence</b></td><td><code>Elastic&nbsp;Stack&nbsp;(SIEM)</code> <code>honeypots</code> <code>hardening</code></td></tr>
<tr><td><b>Code</b></td><td><code>Python</code> <code>Bash</code> <code>Git</code></td></tr>
</table>

## How I work

<table>
<tr>
<td width="33%" valign="top">

**01 / By hand first**

I automate a step only once I've done it manually enough times to know what it should do.

</td>
<td width="33%" valign="top">

**02 / Read before running**

If I'm going to depend on a tool, I read its code before I trust it.

</td>
<td width="33%" valign="top">

**03 / Write it down**

Every module I study and every box I break ends up in my notes.

</td>
</tr>
</table>

<p>
<a href="mailto:adrian@adriansalas.tech">
<picture>
<source media="(max-width: 600px)" srcset="./assets/footer-mobile.svg">
<img src="./assets/footer.svg" width="100%" alt="Available. Open to junior roles in pentesting or SOC, on-site in Spain or remote. Spanish native, English B2.">
</picture>
</a>
</p>

The quickest way to reach me is [adrian@adriansalas.tech](mailto:adrian@adriansalas.tech).

<sub>PS: there is a flag hidden somewhere in this profile. If you find it, tell me how you got there.</sub>
