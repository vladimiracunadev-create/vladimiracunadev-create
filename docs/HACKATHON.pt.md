<div align="center">

# 🛰️ Hackathon NASA Space Apps 2026

[← Voltar ao perfil](../README.pt.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · **Português** · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![pessoas na equipe 6](https://img.shields.io/badge/pessoas%20na%20equipe-6-0969da?style=for-the-badge) ![horas de hackathon 25 h](https://img.shields.io/badge/horas%20de%20hackathon-25%20h-8250df?style=for-the-badge) ![releases publicadas 7](https://img.shields.io/badge/releases%20publicadas-7-1a7f37?style=for-the-badge) ![achados de auditoria 10](https://img.shields.io/badge/achados%20de%20auditoria-10-bc4c00?style=for-the-badge)

🌐 [Aplicação web](https://spherex-planet-x-tau.vercel.app/) · 📦 [Downloads](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Repositório da equipe](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Minha contribuição no NASA Space Apps Challenge 2026: o desafio, o produto, como funciona, o que fiz, a cronologia do fim de semana, as decisões técnicas, os aprendizados e os limites.

## 🎯 O desafio

Planet X and SPHEREx: criar uma ferramenta web pública que mostre imagens do telescópio SPHEREx de um pedaço do céu ao longo do tempo, para ver o que muda.

| Aspecto | Detalhe |
|---|---|
| **Evento** | NASA Space Apps Challenge 2026, sede Santiago |
| **Desafio** | Planet X and SPHEREx, nível avançado |
| **Datas** | sábado 14 e domingo 15 de novembro de 2026 |
| **Apresentação** | 2 minutos de pitch e 2 perguntas |
| **Uso de IA** | permitido, com declaração obrigatória na entrega |
| **Critérios do júri** | impacto, criatividade, validade, relevância e apresentação |

## 🔭 O que é e o que não é

- É um visualizador: quem detecta as mudanças é a pessoa.
- Não é um detector automático nem um modelo de vídeo.
- Foi pensado para qualquer pessoa, não só para astrônomos.
- Em relação ao WiseView, a equipe somou à alternância entre datas o eixo espectral do SPHEREx, com 102 bandas.

## 🌟 Os cinco objetos de teste

O enunciado do desafio nomeia cinco objetos, que serviram de critério de aceitação.

| Objeto | Tipo | O que se espera ver |
|---|---|---|
| **WISE 0855−0714** | anã marrom fria | movimento; fraca em uma única exposição |
| **Barnard's Star** | anã vermelha variável | movimento; satura a imagem |
| **Epsilon Indi B** | par de anãs marrons | o movimento mais claro dos cinco |
| **RW Aurigae** | estrela variável T Tauri | mudança de brilho; satura a imagem |
| **R Draconis** | variável Mira de período longo | curva de luz |

## 🏗️ Arquitetura: dois caminhos

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — sem backend: o Aladin Lite carrega o cubo HiPS do SPHEREx publicado pelo IRSA, com controle de comprimento de onda e catálogos.
- **B** — com backend: o FastAPI consulta o SIA2 por posição, traz as imagens, agrupa por banda, subtrai a luz zodiacal, alinha e devolve imagens ordenadas no tempo.

| Decisão | Motivo |
|---|---|
| **Os dados passam por um backend** | O IRSA não responde com CORS: o navegador não pode pedir esses dados diretamente. |
| **Leitura por faixas HTTP** | Cada imagem completa pesa cerca de 4 MB; por faixas pedem-se só os pixels necessários. |
| **Resposta parcial** | Uma sequência completa ao vivo demora demais: entrega-se o que está pronto e pede-se o resto. |
| **Cache e cinco campos pré-calculados** | A demo não depende do IRSA nem da rede da sala. |

## 👥 A equipe

Seis pessoas com funções separadas desde a primeira hora, em torno de um contrato de API.

| Função | Responsabilidade |
|:-:|---|
| **D1** ★ | Acesso a dados (minha função) |
| D2 | Quadros e espectro |
| V1 | Interface do visualizador |
| V2 | Céu e descoberta |
| C | Coordenação e implantação |
| N | Textos e conteúdo |

<a id="mine"></a>

## 🙋 Minha parte, em detalhe

| Responsabilidade | O que inclui | Referência |
|---|---|---|
| **Acesso a dados (função D1)** | Consultas ao IRSA com cache em disco, endpoint /api/epochs, novas tentativas em erros 502 e pré-cálculo dos 5 campos da demo. | `/api/epochs` |
| **Apps instaláveis** | Interface móvel e PWA; instaladores de desktop com Tauri e APK Android com Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Tela de Downloads** | Botões por plataforma, detecção do dispositivo e instruções de instalação na web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Versão única** | A versão dos instaladores e do APK vem da etiqueta da release; a v0.4.2 é a primeira consistente. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Auditoria de coerência** | Documentação frente ao código: 10 achados registrados como issues e 46 testes do backend executados. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Entrega verificável** | Repositório público com cópia das 7 releases, somas SHA-256 e página de downloads. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Cronologia de versões

As sete releases foram publicadas no repositório da equipe durante o hackathon; os links apontam para a cópia pública.

| Versão | Hora de Santiago | O que inclui |
|---|---|---|
| 🟢 | sáb 14 · 10:00 | início · sábado 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | sáb 14 · 21:48 | Só a PWA; o visualizador já estava publicado na web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | sáb 14 · 22:13 | Primeiros binários nativos: Windows, macOS, Linux e Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | sáb 14 · 23:47 | Estado dos catálogos com nova tentativa, candidatos em movimento, campos pré-calculados e subtração entre datas. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | dom 15 · 00:24 | Espectro SPHEREx e tipo provável no modo descoberta. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | dom 15 · 06:58 | Vista simples e modo ciência, tutorial em dois idiomas e comentários do público. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | dom 15 · 09:51 | Análise Doppler e de movimento próprio; reserva quando o IRSA não responde. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | dom 15 · 10:44 | Nome AstroTrack, tela de Downloads, nova capa e versão única. |
| 🔴 | dom 15 · 11:00 | prazo de entrega · domingo 15, 11:00 |

## 🧰 Tecnologias por camada

| Camada | |
|---|---|
| **Dados e backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Visualizador** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Apps instaláveis** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Implantação e entrega** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Fontes de dados** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Entrega e apresentação

- Roteiro de dois minutos com uma demo que roda sozinha e é narrada com legendas.
- A entrega pedia nome e resumo, link da demo, fontes de dados e declaração de uso de IA.
- Atribuição literal da missão SPHEREx na ferramenta e no README.

## 🔁 O que repetir e o que melhorar

Aprendizados registrados na documentação do projeto.

**✅ Repetir**

- Fixar o contrato da API na primeira hora para trabalhar em paralelo.
- Medir antes de decidir: o estudo dos dados mudou a arquitetura.
- Ter um plano B visível: campos pré-calculados e um vídeo.

**🔧 Melhorar**

- Manter o contrato atualizado com o código: a auditoria encontrou dez diferenças.
- Verificar a implantação completa antes do prazo: o backend ficou na versão 0.0.1.
- Testar com pessoas de fora do tema e em dispositivos reais.
- Atrelar desde o início a versão dos instaladores à etiqueta.

## 🤖 Uso de IA

Usei o Claude Code como assistente de programação para escrever e revisar código das peças de entrega, executar testes, redigir a análise de coerência e publicar as releases; revisei e publiquei esse trabalho.

## 🚧 Limites declarados

- O visualizador, o design e o restante do backend são trabalho de outras pessoas da equipe.
- Os instaladores não são assinados e não foram testados em equipamentos reais.
- Os espectros mostrados pela ferramenta são indicativos, sem qualidade científica.
- Isto descreve minha contribuição, não um resultado do hackathon.

## 📚 Documentação em profundidade

O estudo completo do projeto está no repositório de downloads, em espanhol.

- [O projeto](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Arquitetura](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Dados do SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Apps instaláveis e releases](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Riscos e auditoria](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch e entrega](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
