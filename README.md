# ⚡ Yggdrasil Modular Homelab



<p align="center">
  <img src="https://img.shields.io/badge/Virtualization-Proxmox_VE-E57000?style=flat-square&logo=proxmox&logoColor=white" alt="Proxmox">
  <img src="https://img.shields.io/badge/Networking-VLANs_802.1Q_Zyxel-0284C7?style=flat-square" alt="Networking">
  <img src="https://img.shields.io/badge/CAD_%26_3D-Onshape_%7C_HomeRacker-FACC15?style=flat-square" alt="Hardware">
  <img src="https://img.shields.io/badge/Control_T%C3%A9rmico-MicroPython_%7C_RP_Pico-2563EB?style=flat-square&logo=python&logoColor=white" alt="MicroPython">
</p>


---

## 🧭 ¿Por qué construí este proyecto?

Durante mi formación en ciberseguridad detecté una carencia clara: necesitaba consolidar mis fundamentos reales de **redes y sistemas** antes de seguir avanzando. Dado que las empresas buscan experiencia práctica demostrable y no contaba con presupuesto para adquirir servidores comerciales, decidí fabricarme mi propio entorno de producción desde cero.

Para sacarlo adelante aposté por el ingenio y la reutilización de hardware: desempolvé una impresora 3D que tenía parada en casa y aproveché componentes de equipos antiguos (dos placas base Lenovo V530s y una fuente ATX de 500W rescatada de un sobremesa). Tomando como base las estructuras modulares de [kellerlabs/homeracker](https://github.com/kellerlabs/homeracker), diseñé y adapté mis propias piezas en CAD con **Onshape** —trasladando medidas físicas reales a un chasis a medida— hasta darle forma a este mini-rack en dos plantas.

Al igual que el árbol mitológico que le da nombre, el núcleo de red de este homelab actúa como **Yggdrasil**: el eje central encargado de interconectar todos los nodos y servicios de mi infraestructura doméstica.

---

## 🛠️ Resumen del Hardware

* **Chasis:** Estructura modular en dos plantas diseñada en Onshape e impresa en 3D.
* **Nodos de Cómputo:** 2x Placas base **Lenovo V530s** virtualizadas con **Proxmox VE**.
* **Servicios Core:** 1x **Raspberry Pi 4** con almacenamiento NVMe interno.
* **Control Térmico:** 1x **Raspberry Pi Pico** + sondas **DS18B20** y ventilación PWM.
* **Networking (Yggdrasil):** Router **GL.iNet Beryl AX** + Switch gestionable **Zyxel GS1200-8** + Panel de keystones.
* **Alimentación:** Fuente **ATX de 500W** reutilizada.

---

## 🧭 Guía de Documentación del Repositorio

Este `README` funciona como vista general. El detalle técnico, los diagramas y el proceso real de ingeniería están divididos en los siguientes documentos:

| Documento | Contenido principal |
| :--- | :--- |
| 🏛️ **[Arquitectura y Distribución](./docs/architecture.md)** | Disposición interna del chasis, distribución eléctrica (+12V / +5V), pinout de la Raspberry Pi Pico y esquema de sensores. |
| 🌐 **[Arquitectura y Diseño de Red](./docs/networking.md)** | Evolución de red plana a topología segmentada, 5 VLANs (`10`–`50`), puertos Trunk/Access, firewall y VPN **WireGuard**. |
| 📝 **[Diario de Troubleshooting](./docs/troubleshooting.md)** | Casos reales de resolución de incidencias (mecánicas, eléctricas y de BIOS) con comparativas de *Antes/Después* y retos abiertos. |
| 💻 **[Configs y Código](./configs/)** | Scripts funcionales (control térmico en MicroPython, automatizaciones) y configuraciones de red anonimizadas. |

## 📸 Estado Actual del Montaje

_(Esta imagen se irá actualizando a medida que avance el ensamblaje físico del chasis, el cableado de la fuente y la finalización de la tapas)._

  <table>
    <tr>
      <td colspan="4" align="center">
        <img src="./assets/assembly/status25-11.png" alt="Vista principal"><br>
        <strong>📅 25/11/2026 — Cubierta del ventilador, modificación de la parte trasera para incluir un keystone </strong>
      </td>
    </tr>
    <tr>
      <td align="center">
        <img src="./assets/assembly/status15-11.jpg" alt="Detalle 1" width="160"><br>
        <sub>📅 15/11/2026</sub>
      </td>
      <td align="center">
        <img src="./assets/assembly/status10-11.jpg" alt="Detalle 2" width="160"><br>
        <sub>📅 10/11/2026</sub>
      </td>
      <td align="center">
        <img src="./assets/assembly/status8-09.png" alt="Detalle 3" width="160"><br>
        <sub>📅 08/09/2026</sub>
      </td>
      <td align="center">
        <img src="./assets/assembly/status16-08.png" alt="Detalle 4" width="160"><br>
        <sub>📅 18/08/2026</sub>
      </td>
    </tr>
  </table>

---



