# S.I.A. — Scrittura Industriale Agentica

> Un sistema di orchestrazione multi-agente per la scrittura automatica di fiction, costruito su GitHub Copilot e VS Code.

## Panoramica

SIA è un metodo e un workspace che permette a un "branco" di agenti IA di scrivere narrativa (racconti, romanzi, novelle) **senza alcun intervento umano**. L'utente preme il pulsante di avvio e attende il testo finale.

Il sistema sfrutta gli [agenti personalizzati di GitHub Copilot](https://docs.github.com/en/copilot/customizing-copilot/extending-copilot-chat-in-vs-code/creating-a-custom-chat-agent-in-vs-code) (chat agents) definiti in `.github/agents/` e orchestrati tramite sub-agent invocations all'interno di VS Code.

## Architettura

### Ruoli

| Ruolo | Descrizione |
|---|---|
| **Author** | Agente principale e orchestratore. Segue il metodo SIA fase per fase, assegna il lavoro ai sotto-agenti e raccoglie i risultati. Non scrive testo narrativo. |
| **Writer** (×3) | Sotto-agenti creativi. Ricevono un Form dall'Author, lo compilano secondo la propria Persona letteraria e lo restituiscono. Lavorano in parallelo (Writer A, B, C). |
| **Composer** | Sotto-agente di sintesi. Riceve i Form individuali dei 3 Writer e li fonde in un unico documento "ufficiale", con approccio conservativo. |
| **Reviewer** | Sotto-agente di revisione. Interviene nelle fasi finali per controllare coerenza, continuità narrativa, e produrre il testo definitivo con titolo. |

### Le 8 Fasi

1. **Soggetto** — L'Author inventa un tema/soggetto ad alto livello.
2. **Persona degli Scrittori** — L'Author crea 3 personalità letterarie casuali per i Writer.
3. **Scaletta** — I 3 Writer compilano ciascuno un Form di Scaletta; il Composer le fonde in una Scaletta ufficiale.
4. **Schede Personaggi** — Per ogni personaggio menzionato nella Scaletta, il ciclo Writer×3 → Composer produce una Scheda Personaggio.
5. **Schede Luoghi** — Come la fase 4, ma per i luoghi.
6. **Scheda Stile** — Come la fase 3, ma per lo stile narrativo.
7. **Bozze** — Il Reviewer verifica la Scaletta per coerenza, poi i Writer producono le bozze delle parti della storia, fuse dal Composer.
8. **Testo Finale** — Il Reviewer rivede, corregge, segmenta in capitoli e sceglie il titolo. Il risultato è salvato in `final-text.md`.

## Struttura dei file

```
documents/
    current-phase.md              # Fase corrente del workflow
    subject.md                    # Soggetto della storia
    final-text.md                 # Testo finale completato
    writers-personas/
        A.md, B.md, C.md         # Personalità dei 3 Writer
    story-forms/                  # Documenti "ufficiali" (output del Composer)
        outline.md
        style.md
        characters/
        locations/
        drafts/
    individual-story-forms/       # Form individuali dei Writer
        outlines/
        characters/
        locations/
        style/
        drafts/
archive/                          # Storie precedenti completate
.github/
    copilot-instructions.md       # Linee guida generali del progetto
    agents/
        author.md                 # Istruzioni agente Author
        writer.md                 # Istruzioni agente Writer
        composer.md               # Istruzioni agente Composer
        reviewer.md               # Istruzioni agente Reviewer
```

## Requisiti

- [VS Code](https://code.visualstudio.com/) 1.109+
- [GitHub Copilot](https://github.com/features/copilot) con accesso ad agenti personalizzati e sub-agent invocations
- Un abbonamento Copilot o Claude per utilizzare il modello predefinito (Claude Opus 4.6)

## Utilizzo

1. Aprire il workspace in VS Code.
2. Assicurarsi che la cartella `documents/` sia vuota (eventuali lavori precedenti vanno spostati in `archive/`).
3. Aprire la chat di Copilot e invocare `@Author`.
4. Indicare la lunghezza desiderata (racconto, romanzo, ecc.) e la lingua.
5. L'Author gestirà autonomamente tutte le 8 fasi, producendo il testo finale in `documents/final-text.md`.

## Principi di design

- **Zero intervento umano**: dopo l'avvio, l'intero processo è autonomo.
- **Diversità creativa**: 3 Writer con personalità diverse producono varianti indipendenti; il Composer seleziona e armonizza gli elementi migliori.
- **Entropia controllata**: gli agenti usano il timestamp corrente come fonte di entropia per evitare di ricadere nelle scelte più prevedibili.
- **Separazione dei ruoli**: i documenti vengono passati tra agenti solo tramite percorsi file, mai come testo inline.
- **Tracciabilità**: ogni fase produce artefatti persistenti su disco, rendendo il processo ispezionabile e ripetibile.

---

# S.I.A. — Smart Intelligence for Agentic Writing

> A multi-agent orchestration system for automated fiction writing, built on GitHub Copilot and VS Code.

## Overview

SIA is a method and workspace that enables a pack of AI agents to write fiction (short stories, novels, novellas) with **no human intervention**. The user pushes the start button and waits for the final output.

The system leverages [GitHub Copilot custom chat agents](https://docs.github.com/en/copilot/customizing-copilot/extending-copilot-chat-in-vs-code/creating-a-custom-chat-agent-in-vs-code) defined in `.github/agents/` and orchestrated via sub-agent invocations within VS Code.

## Architecture

### Roles

| Role | Description |
|---|---|
| **Author** | Main agent and orchestrator. Follows the SIA method phase by phase, assigns work to sub-agents, and collects results. Does not write narrative text. |
| **Writer** (×3) | Creative sub-agents. Receive a Form from the Author, fill it out according to their literary Persona, and return it. Work in parallel (Writer A, B, C). |
| **Composer** | Synthesis sub-agent. Receives the 3 Writers' individual Forms and merges them into a single "official" document, taking a conservative approach. |
| **Reviewer** | Review sub-agent. Steps in during the final phases to check consistency, narrative continuity, and produce the definitive text with a title. |

### The 8 Phases

1. **Subject** — The Author invents a high-level theme/subject.
2. **Writers' Personas** — The Author creates 3 randomized literary personalities for the Writers.
3. **Story Outline** — The 3 Writers each fill out an Outline Form; the Composer merges them into an official Outline.
4. **Character Cards** — For each character mentioned in the Outline, the Writer×3 → Composer cycle produces a Character Card.
5. **Location Cards** — Same as Phase 4, but for locations.
6. **Style Card** — Same as Phase 3, but for narrative style.
7. **Story Drafts** — The Reviewer checks the Outline for consistency, then the Writers produce draft parts of the story, merged by the Composer.
8. **Final Text** — The Reviewer proofreads, edits, segments into chapters, and chooses a title. The result is saved to `final-text.md`.

## File Structure

```
documents/
    current-phase.md              # Current workflow phase
    subject.md                    # Story subject
    final-text.md                 # Completed final text
    writers-personas/
        A.md, B.md, C.md         # Personalities of the 3 Writers
    story-forms/                  # "Official" documents (Composer output)
        outline.md
        style.md
        characters/
        locations/
        drafts/
    individual-story-forms/       # Individual Writer Forms
        outlines/
        characters/
        locations/
        style/
        drafts/
archive/                          # Previously completed stories
.github/
    copilot-instructions.md       # General project guidelines
    agents/
        author.md                 # Author agent instructions
        writer.md                 # Writer agent instructions
        composer.md               # Composer agent instructions
        reviewer.md               # Reviewer agent instructions
```

## Requirements

- [VS Code](https://code.visualstudio.com/) 1.109+
- [GitHub Copilot](https://github.com/features/copilot) with access to custom agents and sub-agent invocations
- A Copilot or Claude subscription to use the default model (Claude Opus 4.6)

## Usage

1. Open the workspace in VS Code.
2. Make sure the `documents/` folder is empty (move previous work to `archive/`).
3. Open the Copilot chat and invoke `@Author`.
4. Specify the desired length (short story, novel, etc.) and language.
5. The Author will autonomously manage all 8 phases, producing the final text at `documents/final-text.md`.

## Design Principles

- **Zero human intervention**: after launch, the entire process is autonomous.
- **Creative diversity**: 3 Writers with distinct personalities produce independent variants; the Composer selects and harmonizes the best elements.
- **Controlled entropy**: agents use the current timestamp as an entropy source to avoid falling into the most predictable choices.
- **Role separation**: documents are passed between agents only via file paths, never as inline text.
- **Traceability**: every phase produces persistent artifacts on disk, making the process inspectable and repeatable.
