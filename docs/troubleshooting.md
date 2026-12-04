# 📝 Diario de Ingeniería y Resolución de Incidencias

Este documento recoge los retos técnicos, fallos de diseño, diagnósticos eléctricos y mejoras que he ido resolviendo durante la construcción del homelab, así como las ampliaciones planificadas.

## 📋 Índice Rápido de Incidencias

| ID | Incidencia / Caso de Estudio | Área | Estado |
| :---: | :--- | :--- | :---: |
| **[#01](#issue-01)** | Alojamiento interno del SSD NVMe y reorientación de la Raspberry Pi 4 | Hardware / Chasis | 🟢 Resuelto |
| **[#02](#issue-02)** | Diseño del chasis a medida para las placas base en la planta inferior | Diseño CAD / Térmica | 🟢 Resuelto |
| **[#03](#issue-03)** | Espacios tolerantes y parches modulares hexagonales en el frontal superior | Diseño CAD / 3D | 🟢 Resuelto |
| **[#04](#issue-04)** | Rediseño y reimpresión de las tapas laterales inferiores con embudos térmicos | Diseño CAD / Térmica | 🟢 Resuelto |
| **[#05](#issue-05)** | Integración de discos duros en formato Hotswap (NAS / RAID) | Almacenamiento | 🟡 Planificado |
| **[#06](#issue-06)** | Cubierta superior para cerrar el hueco de la montura estándar de rack | Diseño CAD / 3D | 🟢 Resuelto |
| **[#07](#issue-07)** | Rediseño de la tapa trasera para añadir keystone y despejar el frontal | Networking / CAD | 🟢 Resuelto |
| **[#08](#issue-08)** | Ruido constante de la fuente ATX reciclada y sustitución del ventilador (*Fan Swap*) | Térmica / Potencia | 🟢 Resuelto |
| **[#09](#issue-09)** | Desincronización de arranque en los nodos Lenovo y falso contacto en ramales de 12V | Electricidad / BIOS | 🟢 Resuelto |
| **[#10](#issue-10)** | Arnés auxiliar Molex-SATA e integración del control térmico autónomo (RP Pico) | Electrónica / Código | 🟢 Resuelto |

---

<a id="issue-01"></a>
## 🟢 [Issue #01] Alojamiento interno del SSD NVMe y reorientación de la Raspberry Pi 4

* **Contexto del problema:** Para evitar la corrupción de datos típica de las tarjetas MicroSD por escrituras constantes, valoré inicialmente usar un SSD HAT, pero la compatibilidad física y la escasez de opciones adaptadas al espacio compacto complicaban la elección.
* **Solución adoptada:** Opté por reutilizar un disco NVMe en una carcasa externa que tenía por casa. Como el almacenamiento debía quedar completamente oculto dentro del chasis, decidí rotar físicamente la Raspberry Pi 4 para facilitar el conexionado de los cables de forma interna.
* **Registro fotográfico:**

<table>
  <tr>
    <td align="center" width="50%">
      <img src="../assets/issues/raspi_antes.png" alt="Raspberry Pi antes de la modificación" width="400"><br>
      <sub><strong>Antes:</strong> Disposición inicial sin SSD interno.</sub>
    </td>
    <td align="center" width="50%">
      <img src="../assets/issues/raspi_despues.png" alt="Raspberry Pi después de girarla e integrar el NVMe" width="400"><br>
      <sub><strong>Después:</strong> Raspberry Pi reorientada con el NVMe integrado.</sub>
    </td>
  </tr>
</table>

---

<a id="issue-02"></a>
## 🟢 [Issue #02] Diseño del chasis a medida para las placas base en la planta inferior

* **Contexto del problema:** Alojar las dos placas base Lenovo V530s en la planta inferior supuso un reto importante por su volumen. Descarté conservar sus carcasas originales de fábrica por ser demasiado voluminosas y opté por diseñar un chasis modular a medida.
* **Proceso de deliberación y diseño térmico:** Tras valorar distintas opciones para el flujo de aire, elegí una disposición vertical y contrapuesta con los disipadores orientados hacia el exterior. Esta decisión motivó posteriormente el diseño de las tapas laterales con embudos y rejillas para expulsar el aire caliente directamente fuera del chasis.
* **Reto estructural adicional:** Inicialmente planteé un semi-chasis donde las placas colgasen únicamente de un lateral; sin embargo, por seguridad y rigidez estructural, rediseñé el soporte para sujetarlas firmemente por ambos lados.
* **Registro fotográfico:**

<table>
  <tr>
    <td align="center" width="50%">
      <img src="../assets/issues/chasis_placa1.png" alt="Estructura del chasis inferior para las placas Lenovo" width="400"><br>
      <sub>Estructura modular de soporte en la planta inferior.</sub>
    </td>
    <td align="center" width="50%">
      <img src="../assets/issues/chasis_placa2.jpg" alt="Montaje vertical de las placas Lenovo en el chasis" width="400"><br>
      <sub>Placas base Lenovo montadas en vertical con sujeción bilateral.</sub>
    </td>
  </tr>
</table>

---

<a id="issue-03"></a>
## 🟢 [Issue #03] Espacios tolerantes y diseño de parches modulares para el frontal superior

* **Contexto del problema:** Al desconocer inicialmente las dimensiones exactas de las unidades de 1U y tener dificultades para visualizar el conjunto completo, imprimí la cara frontal del piso superior por partes. Esto generó un hueco intermedio inútil entre paneles que requería solución sin necesidad de reimprimir las piezas principales.
* **Proceso de diseño de las rejillas:** Diseñé un parche modular en forma de rejillas hexagonales que encajaran a medida en el hueco sobrante:
  * El objetivo era superponer dos rejillas hexagonales (una interior amarilla cuya arista coincidiera con el centro de los hexágonos exteriores negros).
  * Tras descartar el cambio de filamento a mitad de impresión por complejidad, opté por imprimir ambas piezas por separado y ensamblarlas después.
* **Registro fotográfico:**

<table>
  <tr>
    <td align="center" width="50%">
      <img src="../assets/issues/huecosrack.png" alt="Separación inicial entre paneles de 1U" width="400"><br>
      <sub><strong>Antes:</strong> Espacio sobrante entre paneles tras el primer montaje.</sub>
    </td>
    <td align="center" width="50%">
      <img src="../assets/issues/nohuecosrack.png" alt="Rejillas modulares instaladas en el frontal superior" width="400"><br>
      <sub><strong>Después:</strong> Parche de rejillas hexagonales ensamblado e instalado.</sub>
    </td>
  </tr>
</table>

---

<a id="issue-04"></a>
## 🟢 [Issue #04] Rediseño y reimpresión de las tapas laterales inferiores con embudos térmicos

* **Contexto del problema:** Las tapas laterales de la planta inferior necesitaban embudos específicos para canalizar y expulsar directamente el aire caliente de los disipadores de CPU hacia el exterior.
* **Retos y fallos de la primera versión:**
  * La unión mecánica inicial entre las dos mitades de cada tapa no ofreció la rigidez ni el ajuste esperado, fallando el ensamblaje.
  * Además, al imprimir las piezas de una sola vez, la rejilla situada en la salida de aire resultaba estructuralmente demasiado débil y terminó partiéndose.
* **Solución aplicada:**
  * Modifiqué por completo el diseño de las uniones en Onshape para corregir las tolerancias.
  * Dividí el conjunto en piezas independientes: imprimí los dos embudos y una rejilla amarilla interior **por separado**, acoplándolos posteriormente a unas tapas reimpresas con el nuevo sistema de unión optimizado.
* **Registro fotográfico:**

<table>
  <tr>
    <td align="center" width="50%">
      <img src="../assets/issues/rejilladeb.png" alt="Tapas laterales iniciales con fallos estructurales" width="400"><br>
      <sub><strong>Antes:</strong> Versión inicial con uniones defectuosas y rejilla frágil.</sub>
    </td>
    <td align="center" width="50%">
      <img src="../assets/issues/rejilla_desp.jpg" alt="Tapas laterales definitivas con embudos y rejillas modulares" width="400"><br>
      <sub><strong>Después:</strong> Tapas reimpresas con embudos y rejillas independientes.</sub>
    </td>
  </tr>
</table>

---

<a id="issue-05"></a>
## 🟡 [Issue #05] Planificación futura: Integración de discos duros en formato Hotswap

* **Contexto de la mejora:** Uno de mis objetivos a medio plazo es incorporar dos discos duros para desplegar un sistema de almacenamiento en red (NAS) o un entorno de pruebas RAID dentro del chasis modular.
* **Decisión de diseño:** Aunque una instalación interna fija sería más sencilla, la he descartado. El requisito indispensable es que los discos sean **intercambiables en caliente (*hotswap*)** para mantener la modularidad del conjunto.
* **Referencia técnica seleccionada:** Para resolver el soporte mecánico 3D sin piezas metálicas complejas, utilizaré un diseño de la comunidad 100 % imprimible que requiere únicamente un muelle:
  * **Enlace de referencia (MakerWorld):** [Soporte para disco duro Daier (呆鹅) / Servidor / Caja NAS](https://makerworld.com/zh/models/633465#profileId-558661)
* **Estado actual:** 🟡 **Pendiente de implementación física** (a la espera de completar las fases actuales de software y red).

---

<a id="issue-06"></a>
## 🟢 [Issue #06] Cubierta para el hueco generado por la montura estándar de rack

* **Contexto del problema:** Para darle al frontal un acabado auténtico de rack, utilicé la montura modular de HomeRacker para unidades de 1U. Esta configuración dejaba una abertura en la parte superior que exponía el interior y facilitaba la entrada de polvo.
* **Proceso de deliberación y diseño:** Generé un ensamblaje (*assembly*) en Onshape con las piezas ya impresas para mapear y diseñar una cubierta superior a medida que cerrara el hueco limpiamente:

<div align="center">
  <img src="../assets/assembly/assemblyTapaArriba.png" alt="Ensamblaje CAD de la cubierta superior para la montura rack" width="450"><br>
  <sub><em>Modelado y ajuste de la cubierta superior sobre el ensamblaje CAD.</em></sub>
</div>

* **Registro fotográfico:**

<table>
  <tr>
    <td align="center" width="50%">
      <img src="../assets/issues/huecorack_antes.png" alt="Hueco superior abierto antes de colocar la cubierta" width="400"><br>
      <sub><strong>Antes:</strong> Abertura superior expuesta en el frontal del rack.</sub>
    </td>
    <td align="center" width="50%">
      <img src="../assets/issues/huecorack_des.png" alt="Cubierta superior instalada cerrando el hueco del rack" width="400"><br>
      <sub><strong>Después:</strong> Cubierta superior instalada cerrando el conjunto.</sub>
    </td>
  </tr>
</table>

---

<a id="issue-07"></a>
## 🟢 [Issue #07] Rediseño de la tapa trasera para añadir keystone y despejar el frontal

* **Contexto del problema:** El nuevo diseño de red segmentada me llevó a replantear la distribución física de los keystones y del switch Zyxel, buscando sacar el enlace troncal por la parte posterior para evitar cables cruzando por el frontal.
* **Solución aplicada:** Aprovechando que la tapa trasera de la fuente de alimentación estaba dividida en dos mitades, rediseñé una de ellas en Onshape para integrar el alojamiento exacto de un módulo keystone adicional, dejándolo instalado y operativo.
* **Registro fotográfico:**

<div align="center">
  <img src="../assets/issues/keystoneback_design.png" alt="Diseño y montaje del keystone en la tapa trasera" width="450"><br>
  <sub><em>Tapa trasera modificada en CAD con el alojamiento para keystone integrado.</em></sub>
</div>

---

<a id="issue-08"></a>
## 🟢 [Issue #08] Ruido constante de la fuente ATX reciclada y sustitución del ventilador (*Fan Swap*)

* **Contexto del problema:** Al reutilizar una fuente de alimentación ATX de 500W procedente de un sobremesa antiguo, su ventilador interno giraba continuamente al 100 % de revoluciones por carecer de regulación térmica integrada, generando un ruido excesivo.
* **Proceso de diagnóstico y solución:**
  * Descarté invertir el sentido del flujo del ventilador para mantener intacto el túnel de presión positiva interno y evitar turbulencias con el ventilador superior de extracción de 120 mm.
  * Sustituí el ventilador original de 2 pines por un modelo silencioso PWM de 4 pines, extrayendo su cable de control PWM (`Pin 4`) hacia el exterior de la fuente para gobernarlo desde la Raspberry Pi Pico (`GPIO 10`) con un suelo mínimo de seguridad del 30 %.

---

<a id="issue-09"></a>
## 🟢 [Issue #09] Desincronización de arranque en los nodos Lenovo y falso contacto en ramales de 12V

* **Contexto del problema:** Al dar corriente a la fuente ATX, uno de los nodos Lenovo arrancaba automáticamente mientras el otro permanecía en *standby*. Posteriormente, tras manipular los bifurcadores de 12V, la fuente entró en modo de protección emitiendo un clic continuo al alimentar uno de los equipos.
* **Proceso de diagnóstico y solución:**
  * **Aislamiento físico:** Intercambié de forma cruzada los conectores de alimentación entre ambas placas base Lenovo, confirmando que ambas arrancaban sin problemas y descartando averías en placa o fuente. El fallo residía en una holgura en uno de los terminales adaptados, que solucioné reasentando los pines metálicos.
  * **Sincronización en BIOS:** Igualé en ambas placas base el parámetro energético *Restore on AC Power Loss* (*AC Power Recovery*) para unificar su comportamiento ante cortes o restablecimientos de corriente.

---

<a id="issue-10"></a>
## 🟢 [Issue #10] Arnés auxiliar Molex-SATA e integración del control térmico autónomo (Raspberry Pi Pico)

* **Contexto del problema:** Necesitaba alimentar los ventiladores de 12V y la Raspberry Pi Pico (5V) sin cortar ni intervenir en los ramales principales dedicados a las placas base Lenovo.
* **Proceso de diseño y solución:**
  * **Arnés desmontable:** Modifiqué un adaptador comercial Molex de 4 pines a SATA retirando el conector SATA y soldando un arnés independiente con funda termorretráctil (+12V para ventiladores, +5V hacia el pin `VSYS` de la Pico y masa común `GND`).
  * **Simplificación electrónica:** Al emplear ventiladores PWM de 4 pines (25 kHz) y alimentación compartida en cadena (*daisy-chain*) con canales PWM separados (`GPIO 10` para la fuente y `GPIO 12` para los nodos), descarté el uso de transistores MOSFET externos.
  * **Bus de sensores:** Integré 3 sondas digitales **DS18B20** en paralelo sobre el bus 1-Wire (`GPIO 19`) con una resistencia *pull-up* externa de 4.7 kΩ hacia `3V3`.