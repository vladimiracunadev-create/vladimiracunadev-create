<div align="center">

# 🛰️ Hackathon NASA Space Apps 2026

[← Retour au profil](../README.fr.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · **Français** · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![personnes dans l'équipe 6](https://img.shields.io/badge/personnes%20dans%20l%27%C3%A9quipe-6-0969da?style=for-the-badge) ![heures de hackathon 25 h](https://img.shields.io/badge/heures%20de%20hackathon-25%20h-8250df?style=for-the-badge) ![releases publiées 7](https://img.shields.io/badge/releases%20publi%C3%A9es-7-1a7f37?style=for-the-badge) ![constats d'audit 10](https://img.shields.io/badge/constats%20d%27audit-10-bc4c00?style=for-the-badge)

🌐 [Application web](https://spherex-planet-x-tau.vercel.app/) · 📦 [Téléchargements](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Dépôt de l'équipe](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Ma contribution au NASA Space Apps Challenge 2026 : le défi, le produit, son fonctionnement, ce que j'ai fait, la chronologie du week-end, les décisions techniques, les enseignements et les limites.

## 🎯 Le défi

Planet X and SPHEREx : créer un outil web public montrant les images du télescope SPHEREx d'une portion de ciel au fil du temps, pour voir ce qui change.

| Aspect | Détail |
|---|---|
| **Événement** | NASA Space Apps Challenge 2026, site de Santiago |
| **Défi** | Planet X and SPHEREx, niveau avancé |
| **Dates** | samedi 14 et dimanche 15 novembre 2026 |
| **Présentation** | 2 minutes de pitch et 2 questions |
| **Usage de l'IA** | autorisé, avec déclaration obligatoire dans le rendu |
| **Critères du jury** | impact, créativité, validité, pertinence et présentation |

## 🔭 Ce que c'est et ce que ce n'est pas

- C'est une visionneuse : c'est la personne qui repère les changements.
- Ce n'est ni un détecteur automatique ni un modèle vidéo.
- Elle est pensée pour tout le monde, pas seulement pour les astronomes.
- Par rapport à WiseView, l'équipe a ajouté au clignotement entre dates l'axe spectral de SPHEREx, avec 102 bandes.

## 🌟 Les cinq objets de test

L'énoncé du défi nomme cinq objets, qui ont servi de critère d'acceptation.

| Objet | Type | Ce qu'on doit voir |
|---|---|---|
| **WISE 0855−0714** | naine brune froide | mouvement ; faible sur une seule pose |
| **Barnard's Star** | naine rouge variable | mouvement ; sature l'image |
| **Epsilon Indi B** | paire de naines brunes | le mouvement le plus net des cinq |
| **RW Aurigae** | étoile variable T Tauri | variation d'éclat ; sature l'image |
| **R Draconis** | variable Mira à longue période | courbe de lumière |

## 🏗️ Architecture : deux voies

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — sans backend : Aladin Lite charge le cube HiPS de SPHEREx publié par IRSA, avec un curseur de longueur d'onde et des catalogues.
- **B** — avec backend : FastAPI interroge SIA2 par position, récupère les images, les groupe par bande, soustrait la lumière zodiacale, les aligne et renvoie des images ordonnées dans le temps.

| Décision | Raison |
|---|---|
| **Les données passent par un backend** | IRSA ne répond pas avec CORS : le navigateur ne peut pas demander ces données directement. |
| **Lecture par plages HTTP** | Chaque image complète pèse environ 4 Mo ; par plages, on ne demande que les pixels nécessaires. |
| **Réponse partielle** | Une séquence complète en direct est trop longue : on livre ce qui est prêt et on demande le reste. |
| **Cache et cinq champs précalculés** | La démo ne dépend ni d'IRSA ni du réseau de la salle. |

## 👥 L'équipe

Six personnes aux rôles séparés dès la première heure, autour d'un contrat d'API.

| Rôle | Responsabilité |
|:-:|---|
| **D1** ★ | Accès aux données (mon rôle) |
| D2 | Images et spectre |
| V1 | Interface de la visionneuse |
| V2 | Ciel et découverte |
| C | Coordination et déploiement |
| N | Textes et contenus |

<a id="mine"></a>

## 🙋 Ma part, en détail

| Responsabilité | Ce qu'elle comprend | Référence |
|---|---|---|
| **Accès aux données (rôle D1)** | Requêtes vers IRSA avec cache disque, endpoint /api/epochs, nouvelles tentatives sur erreurs 502 et précalcul des 5 champs de la démo. | `/api/epochs` |
| **Applications installables** | Interface mobile et PWA ; installateurs de bureau avec Tauri et APK Android avec Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Vue Téléchargements** | Boutons par plateforme, détection de l'appareil et instructions d'installation sur le web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Version unique** | La version des installateurs et de l'APK provient du tag de la release ; la v0.4.2 est la première cohérente. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Audit de cohérence** | Documentation face au code : 10 constats ouverts en issues et 46 tests du backend exécutés. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Livraison vérifiable** | Dépôt public avec la copie des 7 releases, sommes SHA-256 et page de téléchargement. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Chronologie des versions

Les sept releases ont été publiées dans le dépôt de l'équipe pendant le hackathon ; les liens mènent à la copie publique.

| Version | Heure de Santiago | Ce qu'elle comprend |
|---|---|---|
| 🟢 | sam. 14 · 10:00 | début · samedi 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | sam. 14 · 21:48 | PWA uniquement ; la visionneuse était déjà publiée sur le web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | sam. 14 · 22:13 | Premiers binaires natifs : Windows, macOS, Linux et Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | sam. 14 · 23:47 | État des catalogues avec nouvelle tentative, candidats en mouvement, champs précalculés et soustraction entre dates. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | dim. 15 · 00:24 | Spectre SPHEREx et type probable en mode découverte. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | dim. 15 · 06:58 | Vue simple et mode science, tutoriel en deux langues et commentaires du public. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | dim. 15 · 09:51 | Analyse Doppler et de mouvement propre ; secours quand IRSA ne répond pas. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | dim. 15 · 10:44 | Nom AstroTrack, vue Téléchargements, nouvel écran d'accueil et version unique. |
| 🔴 | dim. 15 · 11:00 | clôture des rendus · dimanche 15, 11:00 |

## 🧰 Technologies par couche

| Couche | |
|---|---|
| **Données et backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Visionneuse** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Applications installables** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Déploiement et livraison** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Sources de données** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Rendu et présentation

- Script de deux minutes avec une démo qui tourne seule et est racontée par des sous-titres.
- Le rendu demandait un nom et un résumé, le lien de la démo, les sources de données et une déclaration d'usage de l'IA.
- Attribution littérale de la mission SPHEREx dans l'outil et dans le README.

## 🔁 Ce qu'il faut répéter et améliorer

Enseignements consignés dans la documentation du projet.

**✅ À répéter**

- Fixer le contrat d'API dès la première heure pour travailler en parallèle.
- Mesurer avant de décider : l'étude des données a changé l'architecture.
- Avoir un plan B visible : champs précalculés et une vidéo.

**🔧 À améliorer**

- Tenir le contrat à jour avec le code : l'audit a trouvé dix écarts.
- Vérifier le déploiement complet avant la clôture : le backend est resté en version 0.0.1.
- Tester avec des personnes extérieures au sujet et sur des appareils réels.
- Lier dès le départ la version des installateurs au tag.

## 🤖 Usage de l'IA

J'ai utilisé Claude Code comme assistant de programmation pour écrire et relire le code des éléments de livraison, exécuter des tests, rédiger l'analyse de cohérence et publier les releases ; j'ai relu et publié ce travail.

## 🚧 Limites déclarées

- La visionneuse, le design et le reste du backend sont le travail d'autres membres de l'équipe.
- Les installateurs ne sont pas signés et n'ont pas été testés sur du matériel réel.
- Les spectres affichés par l'outil sont indicatifs, sans qualité scientifique.
- Ceci décrit ma contribution, pas un résultat du hackathon.

## 📚 Documentation approfondie

L'étude complète du projet se trouve dans le dépôt de téléchargements, en espagnol.

- [Le projet](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Architecture](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Données SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Applications installables et releases](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Risques et audit](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch et rendu](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
