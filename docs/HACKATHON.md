<div align="center">

# 🛰️ Hackatón NASA Space Apps 2026

[← Volver al perfil](../README.md)

**🌐** **Español** · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![personas en el equipo 6](https://img.shields.io/badge/personas%20en%20el%20equipo-6-0969da?style=for-the-badge) ![horas de hackatón 25 h](https://img.shields.io/badge/horas%20de%20hackat%C3%B3n-25%20h-8250df?style=for-the-badge) ![releases publicados 7](https://img.shields.io/badge/releases%20publicados-7-1a7f37?style=for-the-badge) ![hallazgos de auditoría 10](https://img.shields.io/badge/hallazgos%20de%20auditor%C3%ADa-10-bc4c00?style=for-the-badge)

🌐 [Aplicación web](https://spherex-planet-x-tau.vercel.app/) · 📦 [Descargas](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Repositorio del equipo](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Mi contribución en el NASA Space Apps Challenge 2026: el desafío, el producto, cómo funciona, qué hice yo, la cronología del fin de semana, las decisiones técnicas, los aprendizajes y los límites.

## 🎯 El desafío

Planet X and SPHEREx: crear una herramienta web pública que muestre imágenes del telescopio SPHEREx de un parche de cielo a lo largo del tiempo, para ver qué cambia.

| Aspecto | Detalle |
|---|---|
| **Evento** | NASA Space Apps Challenge 2026, sede Santiago |
| **Desafío** | Planet X and SPHEREx, nivel avanzado |
| **Fechas** | sábado 14 y domingo 15 de noviembre de 2026 |
| **Presentación** | 2 minutos de exposición y 2 preguntas |
| **Uso de IA** | permitido, con declaración obligatoria en la entrega |
| **Criterios del jurado** | impacto, creatividad, validez, relevancia y presentación |

## 🔭 Qué es y qué no es

- Es un visor: quien detecta los cambios es la persona.
- No es un detector automático ni un modelo de video.
- Está pensado para cualquier persona, no solo para astrónomos.
- Frente a WiseView, el equipo sumó al parpadeo entre fechas el eje espectral de SPHEREx, con 102 bandas.

## 🌟 Los cinco objetos de prueba

El enunciado del desafío nombra cinco objetos, que sirvieron como criterio de aceptación.

| Objeto | Tipo | Qué se espera ver |
|---|---|---|
| **WISE 0855−0714** | enana marrón fría | movimiento; débil en una sola exposición |
| **Barnard's Star** | enana roja variable | movimiento; satura la imagen |
| **Epsilon Indi B** | par de enanas marrones | el movimiento más claro de los cinco |
| **RW Aurigae** | estrella variable T Tauri | cambio de brillo; satura la imagen |
| **R Draconis** | variable Mira de período largo | curva de luz |

## 🏗️ Arquitectura: dos vías

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — sin backend: Aladin Lite carga el cubo HiPS de SPHEREx que publica IRSA, con deslizador de longitud de onda y catálogos.
- **B** — con backend: FastAPI consulta SIA2 por posición, trae las imágenes, las agrupa por banda, resta la luz zodiacal, las alinea y devuelve imágenes ordenadas en el tiempo.

| Decisión | Motivo |
|---|---|
| **Los datos pasan por un backend** | IRSA no responde con CORS: el navegador no puede pedir esos datos directamente. |
| **Lectura por rangos HTTP** | Cada imagen completa pesa cerca de 4 MB; por rangos se piden solo los píxeles necesarios. |
| **Respuesta parcial** | Una secuencia completa en vivo tarda demasiado: se entrega lo listo y se pide el resto. |
| **Caché y cinco campos precalculados** | La demo no depende de IRSA ni de la red de la sala. |

## 👥 El equipo

Seis personas con roles separados desde la primera hora, alrededor de un contrato de API.

| Rol | Responsabilidad |
|:-:|---|
| **D1** ★ | Acceso a datos (mi rol) |
| D2 | Fotogramas y espectro |
| V1 | Interfaz del visor |
| V2 | Cielo y descubrimiento |
| C | Coordinación y despliegue |
| N | Textos y contenido |

<a id="mine"></a>

## 🙋 Mi parte, en detalle

| Responsabilidad | Qué incluye | Referencia |
|---|---|---|
| **Acceso a datos (rol D1)** | Consultas a IRSA con caché en disco, endpoint /api/epochs, reintentos ante errores 502 y precálculo de los 5 campos de la demo. | `/api/epochs` |
| **Apps instalables** | Interfaz móvil y PWA; instaladores de escritorio con Tauri y APK de Android con Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Vista Descargas** | Botones por plataforma, detección del dispositivo e instrucciones de instalación en la web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Versión única** | La versión de instaladores y APK sale de la etiqueta del release; v0.4.2 es la primera consistente. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Auditoría de coherencia** | Documentación frente a código: 10 hallazgos registrados como issues y 46 pruebas del backend ejecutadas. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Entrega verificable** | Repositorio público con copia de los 7 releases, sumas SHA-256 y página de descargas. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Cronología de versiones

Los siete releases se publicaron en el repositorio del equipo durante el hackatón; aquí se enlaza la copia pública.

| Versión | Hora de Santiago | Qué incluye |
|---|---|---|
| 🟢 | sáb 14 · 10:00 | inicio · sábado 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | sáb 14 · 21:48 | Solo la PWA; el visor ya estaba publicado en la web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | sáb 14 · 22:13 | Primeros binarios nativos: Windows, macOS, Linux y Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | sáb 14 · 23:47 | Estado de los catálogos con reintento, candidatos en movimiento, campos precalculados y resta entre fechas. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | dom 15 · 00:24 | Espectro SPHEREx y tipo probable en el modo descubrimiento. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | dom 15 · 06:58 | Vista simple y modo ciencia, tutorial en dos idiomas y comentarios del público. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | dom 15 · 09:51 | Análisis Doppler y de movimiento propio; respaldo cuando IRSA no responde. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | dom 15 · 10:44 | Nombre AstroTrack, vista Descargas, nueva portada y versión única. |
| 🔴 | dom 15 · 11:00 | cierre de entregas · domingo 15, 11:00 |

## 🧰 Tecnologías por capa

| Capa | |
|---|---|
| **Datos y backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Visor** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Apps instalables** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Despliegue y entrega** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Fuentes de datos** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Entrega y presentación

- Guion de dos minutos con una demo que corre sola y se narra con subtítulos.
- La entrega pedía nombre y resumen, enlace a la demo, fuentes de datos y declaración de uso de IA.
- Atribución literal de la misión SPHEREx en la herramienta y en el README.

## 🔁 Qué repetir y qué mejorar

Aprendizajes registrados en la documentación del proyecto.

**✅ Repetir**

- Fijar el contrato de la API en la primera hora para trabajar en paralelo.
- Medir antes de decidir: el estudio de los datos cambió la arquitectura.
- Tener un plan B visible: campos precalculados y un video.

**🔧 Mejorar**

- Mantener el contrato al día con el código: la auditoría encontró diez diferencias.
- Verificar el despliegue completo antes del cierre: el backend quedó en la versión 0.0.1.
- Probar con personas ajenas al tema y en dispositivos reales.
- Atar desde el inicio la versión de los instaladores a la etiqueta.

## 🤖 Uso de IA

Usé Claude Code como asistente de programación para escribir y revisar código de las piezas de entrega, ejecutar pruebas, redactar el análisis de coherencia y publicar los releases; ese trabajo lo revisé y lo publiqué yo.

## 🚧 Límites declarados

- El visor, el diseño y el resto del backend son trabajo de otras personas del equipo.
- Los instaladores no están firmados y no se probaron en equipos reales.
- Los espectros que muestra la herramienta son indicativos, no de calidad científica.
- Esto describe mi contribución, no un resultado del hackatón.

## 📚 Documentación en profundidad

El estudio completo del proyecto está en el repositorio de descargas, en español.

- [El proyecto](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Arquitectura](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Datos de SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Apps instalables y releases](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Riesgos y auditoría](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch y entrega](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
