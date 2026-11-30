<div align="center">

# 🛰️ Hackathon NASA Space Apps 2026

[← Torna al profilo](../README.it.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · **Italiano** · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![persone nel team 6](https://img.shields.io/badge/persone%20nel%20team-6-0969da?style=for-the-badge) ![ore di hackathon 25 h](https://img.shields.io/badge/ore%20di%20hackathon-25%20h-8250df?style=for-the-badge) ![release pubblicate 7](https://img.shields.io/badge/release%20pubblicate-7-1a7f37?style=for-the-badge) ![rilievi di audit 10](https://img.shields.io/badge/rilievi%20di%20audit-10-bc4c00?style=for-the-badge)

🌐 [Applicazione web](https://spherex-planet-x-tau.vercel.app/) · 📦 [Download](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Repository del team](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Il mio contributo al NASA Space Apps Challenge 2026: la sfida, il prodotto, come funziona, cosa ho fatto, la cronologia del fine settimana, le decisioni tecniche, le lezioni apprese e i limiti.

## 🎯 La sfida

Planet X and SPHEREx: creare uno strumento web pubblico che mostri immagini del telescopio SPHEREx di una porzione di cielo nel tempo, per vedere che cosa cambia.

| Aspetto | Dettaglio |
|---|---|
| **Evento** | NASA Space Apps Challenge 2026, sede di Santiago |
| **Sfida** | Planet X and SPHEREx, livello avanzato |
| **Date** | sabato 14 e domenica 15 novembre 2026 |
| **Presentazione** | 2 minuti di pitch e 2 domande |
| **Uso dell'IA** | consentito, con dichiarazione obbligatoria nella consegna |
| **Criteri della giuria** | impatto, creatività, validità, pertinenza e presentazione |

## 🔭 Che cos'è e che cosa non è

- È un visualizzatore: a rilevare i cambiamenti è la persona.
- Non è un rilevatore automatico né un modello video.
- È pensato per chiunque, non solo per astronomi.
- Rispetto a WiseView, il team ha aggiunto al confronto tra date l'asse spettrale di SPHEREx, con 102 bande.

## 🌟 I cinque oggetti di prova

Il testo della sfida nomina cinque oggetti, usati come criterio di accettazione.

| Oggetto | Tipo | Che cosa ci si aspetta di vedere |
|---|---|---|
| **WISE 0855−0714** | nana bruna fredda | movimento; debole in una sola esposizione |
| **Barnard's Star** | nana rossa variabile | movimento; satura l'immagine |
| **Epsilon Indi B** | coppia di nane brune | il movimento più evidente dei cinque |
| **RW Aurigae** | stella variabile T Tauri | variazione di luminosità; satura l'immagine |
| **R Draconis** | variabile Mira di lungo periodo | curva di luce |

## 🏗️ Architettura: due vie

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — senza backend: Aladin Lite carica il cubo HiPS di SPHEREx pubblicato da IRSA, con cursore di lunghezza d'onda e cataloghi.
- **B** — con backend: FastAPI interroga SIA2 per posizione, scarica le immagini, le raggruppa per banda, sottrae la luce zodiacale, le allinea e restituisce immagini ordinate nel tempo.

| Decisione | Motivo |
|---|---|
| **I dati passano da un backend** | IRSA non risponde con CORS: il browser non può chiedere quei dati direttamente. |
| **Lettura per intervalli HTTP** | Ogni immagine completa pesa circa 4 MB; con gli intervalli si chiedono solo i pixel necessari. |
| **Risposta parziale** | Una sequenza completa dal vivo richiede troppo tempo: si consegna ciò che è pronto e si chiede il resto. |
| **Cache e cinque campi precalcolati** | La demo non dipende da IRSA né dalla rete della sala. |

## 👥 Il team

Sei persone con ruoli separati fin dalla prima ora, attorno a un contratto di API.

| Ruolo | Responsabilità |
|:-:|---|
| **D1** ★ | Accesso ai dati (il mio ruolo) |
| D2 | Fotogrammi e spettro |
| V1 | Interfaccia del visualizzatore |
| V2 | Cielo e scoperta |
| C | Coordinamento e distribuzione |
| N | Testi e contenuti |

<a id="mine"></a>

## 🙋 La mia parte, in dettaglio

| Responsabilità | Che cosa comprende | Riferimento |
|---|---|---|
| **Accesso ai dati (ruolo D1)** | Interrogazioni a IRSA con cache su disco, endpoint /api/epochs, nuovi tentativi sugli errori 502 e precalcolo dei 5 campi della demo. | `/api/epochs` |
| **App installabili** | Interfaccia mobile e PWA; installer desktop con Tauri e APK Android con Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Vista Download** | Pulsanti per piattaforma, rilevamento del dispositivo e istruzioni di installazione sul web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Versione unica** | La versione di installer e APK deriva dal tag della release; la v0.4.2 è la prima coerente. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Audit di coerenza** | Documentazione contro codice: 10 rilievi registrati come issue e 46 test del backend eseguiti. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Consegna verificabile** | Repository pubblico con copia delle 7 release, checksum SHA-256 e pagina di download. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Cronologia delle versioni

Le sette release sono state pubblicate nel repository del team durante l'hackathon; i link portano alla copia pubblica.

| Versione | Ora di Santiago | Che cosa comprende |
|---|---|---|
| 🟢 | sab 14 · 10:00 | inizio · sabato 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | sab 14 · 21:48 | Solo la PWA; il visualizzatore era già pubblicato sul web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | sab 14 · 22:13 | Primi binari nativi: Windows, macOS, Linux e Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | sab 14 · 23:47 | Stato dei cataloghi con nuovo tentativo, candidati in movimento, campi precalcolati e sottrazione tra date. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | dom 15 · 00:24 | Spettro SPHEREx e tipo probabile in modalità scoperta. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | dom 15 · 06:58 | Vista semplice e modalità scienza, tutorial in due lingue e commenti del pubblico. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | dom 15 · 09:51 | Analisi Doppler e di moto proprio; riserva quando IRSA non risponde. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | dom 15 · 10:44 | Nome AstroTrack, vista Download, nuova schermata iniziale e versione unica. |
| 🔴 | dom 15 · 11:00 | scadenza consegne · domenica 15, 11:00 |

## 🧰 Tecnologie per livello

| Livello | |
|---|---|
| **Dati e backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Visualizzatore** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **App installabili** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Distribuzione e consegna** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Fonti dei dati** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Consegna e presentazione

- Copione di due minuti con una demo che gira da sola ed è narrata con sottotitoli.
- La consegna chiedeva nome e sintesi, link alla demo, fonti dei dati e dichiarazione d'uso dell'IA.
- Attribuzione letterale della missione SPHEREx nello strumento e nel README.

## 🔁 Cosa ripetere e cosa migliorare

Lezioni registrate nella documentazione del progetto.

**✅ Ripetere**

- Fissare il contratto dell'API nella prima ora per lavorare in parallelo.
- Misurare prima di decidere: lo studio dei dati ha cambiato l'architettura.
- Avere un piano B visibile: campi precalcolati e un video.

**🔧 Migliorare**

- Tenere il contratto allineato al codice: l'audit ha trovato dieci differenze.
- Verificare l'intera distribuzione prima della scadenza: il backend è rimasto alla versione 0.0.1.
- Provare con persone estranee al tema e su dispositivi reali.
- Legare fin dall'inizio la versione degli installer al tag.

## 🤖 Uso dell'IA

Ho usato Claude Code come assistente di programmazione per scrivere e rivedere il codice delle parti di consegna, eseguire test, redigere l'analisi di coerenza e pubblicare le release; ho rivisto e pubblicato io quel lavoro.

## 🚧 Limiti dichiarati

- Visualizzatore, design e il resto del backend sono lavoro di altre persone del team.
- Gli installer non sono firmati e non sono stati provati su dispositivi reali.
- Gli spettri mostrati dallo strumento sono indicativi, non di qualità scientifica.
- Questo descrive il mio contributo, non un risultato dell'hackathon.

## 📚 Documentazione approfondita

Lo studio completo del progetto è nel repository dei download, in spagnolo.

- [Il progetto](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Architettura](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Dati di SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [App installabili e release](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Rischi e audit](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch e consegna](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
