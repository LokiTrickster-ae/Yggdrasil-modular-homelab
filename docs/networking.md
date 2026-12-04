# 🌐 Arquitectura y Diseño de Red

## 🕸️ 1. Situación inicial (Topología plana)

Antes de desplegar el homelab, mi red doméstica dependía íntegramente del **HGU de la operadora** actuando como ONT, router, firewall y punto de acceso Wi-Fi. Todos los clientes, tanto cableados a través de un switch no gestionable como inalámbricos, convivían dentro de un único dominio de broadcast y subred plana.

Esta topología presentaba varias limitaciones críticas para alojar servicios autoalojados de forma segura:

* **Ausencia de segmentación (Red plana):** Los dispositivos IoT, mis equipos personales y los nodos del laboratorio compartían la misma subred sin aislamiento a nivel de capa 2 ni control de tráfico entre ellos.
* **Limitaciones de gestión y enrutamiento:** El firmware del router de operadora restringía la creación de VLANs (802.1Q), reglas granulares de firewall y el despliegue nativo de túneles VPN seguros para acceso remoto.
* **Escalabilidad reducida:** Al no contar con conmutación gestionable ni separación lógica de tráfico, añadir servidores o servicios expuestos suponía un riesgo directo para los equipos principales de casa.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/assets/diagrams/DiagramaRedAntes_dark.png">
    <source media="(prefers-color-scheme: light)" srcset="/assets/diagrams/DiagramaRedAntes_light.png">
    <img alt="Arquitectura objetivo segmentada por VLANs" src="/assets/diagrams/DiagramaRed_light.png" width="650">
  </picture>
</div>

---

## 🏗️ 2. Arquitectura objetivo (Diseño segmentado — En despliegue)

Para resolver las limitaciones de la red plana y construir una base segura para el homelab, diseñé una topología segmentada mediante **VLANs (802.1Q)** delegando la gestión principal de la red a un router propio (**GL.iNet GL-MT3000 / Beryl AX**) y conmutación gestionable (**Zyxel GS1200-8**).

### 🛠️ Decisiones clave de diseño

| Componente / Área | Decisión que adopté | Justificación técnica |
| :--- | :--- | :--- |
| **Router principal** | GL.iNet GL-MT3000 (Beryl AX) | Asume el rol de gateway, firewall entre VLANs, punto de acceso Wi-Fi principal y servidor VPN (WireGuard). |
| **Integración ISP** | HGU con Wi-Fi apagado y DMZ al Beryl | Mantiene la conectividad de fibra de Movistar evitando interferencias inalámbricas y simplificando el reenvío de puertos hacia el nuevo firewall (asumiendo doble NAT controlado). |
| **Conmutación** | Zyxel GS1200-8 conectado vía Trunk 802.1Q | Me permite transportar múltiples VLANs desde el puerto LAN del Beryl y asignar puertos individuales en modo *access* según el perfil de cada equipo. |
| **Aislamiento del Lab** | Nodos en VLAN dedicada (`VLAN 20`) | Separa los servicios de infraestructura (Raspberry Pi 4 para DNS/logs y nodos Lenovo V530s) de mis equipos de uso diario. |
| **Equipos personales** | Switch anterior y PC en `VLAN 30` | Reutilizo el switch no gestionable existente aislándolo en una VLAN de confianza independiente del laboratorio. |
| **Cobertura Cocina** | Repetidor TP-Link sobre SSID de confianza | Solución pragmática inicial para extender cobertura inalámbrica sin obra; migrable a punto de acceso cableado si requiero mayor rendimiento. |

<div align="center">
    <img src="../assets/diagrams/DiagramaRedDespues.png" alt="Arquitectura objetivo segmentada por VLANs" width="650" /><br>
    <sub><em>Diagrama de topología segmentada objetivo (pendiente de generación).</em></sub>
</div>

---

## 🔢 3. Plan de Direccionamiento IP y Segmentación (VLANs)

Dividí la red en cinco dominios de broadcast independientes sobre el estándar **IEEE 802.1Q**, utilizando el esquema de direccionamiento `192.168.<VLAN_ID>.0/24` para facilitar la identificación visual de cada subred en logs y reglas de cortafuegos:

| VLAN ID | Nombre / Zona | Subred (CIDR) | Gateway | Dispositivos y propósito | Estado |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **`10`** | **MANAGEMENT / LAN** | `192.168.10.0/24` | `192.168.10.1` | Infraestructura troncal de red (gestión del router Beryl AX y del switch Zyxel GS1200-8). | 🟢 Activa |
| **`20`** | **LAB** | `192.168.20.0/24` | `192.168.20.1` | Servidores y servicios autoalojados (Raspberry Pi 4 y nodos de cómputo Lenovo V530s). | 🟢 Activa |
| **`30`** | **TRUST** | `192.168.30.0/24` | `192.168.30.1` | Equipos personales de uso diario (portátil, teléfonos móviles, switch secundario y repetidor). | 🟢 Activa |
| **`40`** | **IoT** | `192.168.40.0/24` | `192.168.40.1` | Dispositivos domóticos y microcontroladores (ESP32, sensores y actuadores) aislados del resto de la red. | 🟢 Activa |
| **`50`** | **GUEST** | `192.168.50.0/24` | `192.168.50.1` | Red aislada para invitados con acceso exclusivo a internet (WAN). | 🟡 Interfaz creada (SSID pendiente) |

---

## 🔌 4. Asignación de Puertos — Switch Zyxel GS1200-8

El switch gestionable actúa como núcleo físico de distribución (*Yggdrasil*), recibiendo todas las etiquetas VLAN desde el router principal mediante un enlace troncal y entregando tráfico sin etiquetar (*untagged*) a cada dispositivo final:

| Puerto | Modo | VLAN Asignada (PVID) | Etiquetado 802.1Q | Conexión física / Destino |
| :---: | :--- | :--- | :--- | :--- |
| **Puerto 1** | **Trunk** | `10` (Nativa) | **Tagged:** `10, 20, 30, 40, 50` | Enlace troncal hacia puerto LAN del router **GL.iNet Beryl AX**. |
| **Puerto 2** | **Access** | `30` (`TRUST`) | **Untagged:** `30` | Switch no gestionable secundario (equipos personales de casa). |
| **Puertos 3 – 5** | **Access** | `20` (`LAB`) | **Untagged:** `20` | Nodos del laboratorio (**Raspberry Pi 4** y **nodos Lenovo V530s**). |
| **Puertos 6 – 8** | *Libres* | — | — | Reservados para futuras ampliaciones o puntos de acceso cableados. |

---

## 🛡️ 5. Políticas de Firewall y Enrutamiento entre Zonas (OpenWrt)

> 🚧 **Sección en desarrollo:** Las políticas granulares de cortafuegos entre zonas se encuentran actualmente en fase de despliegue y pruebas en LuCI.

El diseño de seguridad que estoy implementando se rige bajo el principio de **mínimo privilegio** mediante cortafuegos con estado (*stateful firewall*):

* **Aislamiento lateral:** Las zonas `IoT` (`VLAN 40`) y `GUEST` (`VLAN 50`) tienen bloqueado el tráfico de inicio hacia `MANAGEMENT`, `LAB` y `TRUST`.
* **Comunicación controlada con domótica:** Acceso asimétrico desde la instancia de Home Assistant en `LAB` hacia los dispositivos de `IoT`, habilitando únicamente los puertos estrictamente necesarios (API/ESPHome, HTTP o MQTT) sin exponer la red del laboratorio.
* **Servicios esenciales de red:** Reglas de entrada (*Input*) acotadas hacia el router para resolución DNS (`TCP/UDP 53`) y asignación dinámica de direcciones DHCP (`UDP 67-68`) según el perfil de aislamiento de cada subred.

---
---

## 🔐 6. Acceso Remoto Seguro (VPN WireGuard)

Para administrar el homelab y acceder a los servicios internos desde el exterior sin exponer puertos de gestión ni interfaces web directamente a internet, implementé un servidor **WireGuard** en el router **GL.iNet Beryl AX** (recibiendo el tráfico redirigido desde la DMZ del HGU de Movistar).

* **Topología *Full-Tunnel* (`0.0.0.0/0`) sobre zona `TRUST`:** Actualmente el túnel enruta el 100 % del tráfico de mis dispositivos remotos hacia la red doméstica, integrando al cliente dentro de la zona de confianza (`TRUST`, `VLAN 30`). De este modo dispongo de acceso directo tanto a los nodos de administración (`MANAGEMENT` y `LAB`) como a la salida a internet filtrada por mi propio servidor DNS (**Pi-hole**) con la IP pública de mi hogar.
* **Cifrado en redes no confiables:** Este enfoque protege de extremo a extremo todo mi tráfico cuando opero desde redes Wi-Fi públicas o de clientes, evitando la inspección de paquetes en la red local ajena.
* **Rendimiento y movilidad:** Elegí **WireGuard** frente a OpenVPN por su integración nativa en el kernel de Linux, su baja huella criptográfica y su capacidad para mantener la sesión activa de forma instantánea ante cambios de red móvil (4G/5G a Wi-Fi).
* **🟡 Pendiente — Segmentación y *Split-Tunnel*:** En una próxima iteración, junto con el endurecimiento de las reglas de firewall entre zonas, tengo pendiente segregar los clientes VPN y configurar perfiles diferenciados (*Split-Tunnel* exclusivo hacia `LAB` para tareas de administración y *Full-Tunnel* para navegación segura).