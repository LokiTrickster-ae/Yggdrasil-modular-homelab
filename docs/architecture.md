# 🏛️ Arquitectura y Distribución — Yggdrasil Homelab

Este documento detalla la distribución física de los componentes dentro del chasis modular, el reparto de alimentación eléctrica y la integración del sistema de control térmico activo.

*(Para consultar el plan de direccionamiento IP, las 5 VLANs y la asignación de puertos del switch Zyxel, revisa el documento de [Arquitectura y Diseño de Red](./networking.md)).*

---

## 🏗️ 1. Disposición Física del Chasis

La estructura modular impresa en 3D se divide en dos plantas independientes para separar la distribución de red y potencia de los nodos de cómputo:

* **Planta Superior (Exterior — Frontal 3U):**
  * Alberga tres módulos frontales: el panel del switch gestionable Zyxel, el panel de conexiones con keystones y un panel compartido que integra la pantalla LCD y el alojamiento interno de la Raspberry Pi 4.
  * Cubierta superior ventilada con un ventilador de extracción de 120 mm para evacuar el calor ascendente del conjunto.
 > 💻 **Código fuente:** El script de la pantalla LCD está disponible en [`config/yggdrasil_lcd.py`](../config/yggdrasil_lcd.py).

* **Planta Superior (Interior):**
  * Aloja la fuente de alimentación ATX de 500W, el cableado principal de potencia y la Raspberry Pi Pico encargada de la gestión térmica.
  * *Para ver cómo resolví la integración interna del SSD NVMe rotando la Raspberry Pi 4, consulta el [Issue #01](./troubleshooting.md). en el Diario de Troubleshooting*
* **Planta Inferior (Interior):**
  * Destinada exclusivamente a alojar las dos placas base **Lenovo V530s** en **disposición vertical y contrapuesta** (con los disipadores orientados hacia el exterior), prescindiendo de sus carcasas originales de fábrica para reducir volumen.
  * *Para ver las decisiones estructurales del soporte y el diseño de las tapas con embudos de extracción, consulta el [Issue #02](./troubleshooting.md#issue-chasis-inferior) y el [Issue #04](./troubleshooting.md) del Diario de Troubleshooting.*

---

## ⚡ 2. Distribución Eléctrica y Raíles

Toda la infraestructura se alimenta de forma centralizada desde una **fuente ATX de 500W** reutilizada, eliminando adaptadores de corriente externos y repartiendo la carga por raíles:

* **Encendido físico:** Integración de un pulsador (*push-button*) conectado entre el pin `PS_ON#` (cable verde) y masa (`GND`, cable negro) del conector ATX de 24 pines para arrancar la fuente de forma manual.
* **Línea de +12V:**
  * Suministra energía principal a las dos placas base Lenovo mediante bifurcadores comerciales en los conectores de potencia.
  * Alimenta los ventiladores PWM de 4 pines del sistema a través de un arnés auxiliar desmontable.
* **Línea de +5V:**
  * Alimenta de forma estable la **Raspberry Pi 4**, el **switch Zyxel GS1200-8** y la **Raspberry Pi Pico** (a través de su pin `VSYS`).

---

## 🌡️ 3. Control Térmico Activo (Raspberry Pi Pico)

La gestión térmica del chasis se centraliza en una **Raspberry Pi Pico** ejecutando MicroPython, alojada en el interior de la planta superior y alimentada desde el arnés auxiliar Molex-SATA.

* **Bus de Sensores 1-Wire (`GPIO 19`):** Tres sondas digitales **DS18B20** conectadas en paralelo con una resistencia *pull-up* externa de 4.7 kΩ hacia `3V3`:
  * **Sensor `004b`:** Monitoriza la temperatura interna de la fuente de alimentación ATX.
  * **Sensor `00dd`:** Monitoriza la zona térmica del Nodo Lenovo A.
  * **Sensor `0043`:** Monitoriza la zona térmica del Nodo Lenovo B.
* **Canales PWM Independientes (25 kHz):**
  * **`GPIO 10`:** Regula el ventilador silencioso de 4 pines instalado en la fuente ATX (con un suelo mínimo de seguridad del 30 %).
  * **`GPIO 12`:** Regula la ventilación de los nodos Lenovo tomando como referencia la lectura máxima entre los sensores `00dd` y `0043`.

<div align="center">
  <img src="../assets/assembly/picoSensores.png" alt="Montaje de la Raspberry Pi Pico y sensores DS18B20 en la planta superior" width="550"><br>
  <sub><em>Instalación de la Raspberry Pi Pico en el panel lateral de la planta superior junto al bus de sensores DS18B20.</em></sub>
</div>

> 💻 **Código fuente:** El script completo en MicroPython con las curvas térmicas y la lógica *fail-safe* está disponible en [`configs/pico_temperatura.py`](../config/pico_temperatura.py).
>
> 🔧 **Detalle de montaje:** Puedes consultar la adaptación del arnés Molex-SATA y las decisiones electrónicas en el [Issue #10 del Diario de Troubleshooting](./troubleshooting.md#issue-control-termico-pico).

---
