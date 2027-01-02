<p align="center">
  <img src="assets/repo-logo.svg" alt="sensing-automation logo" width="100%">
</p>

# sensing-automation

> 📊 **Docs & visual dashboard:** [docs/README.md](docs/README.md) — stage flow, latest v27 pipeline and repository dashboard charts generated from this repository's own files.

Experiments toward an **AI news "sensing" web app**: a PHP app that reads alert
mails (e.g. Google Alerts) from a mailbox over IMAP or POP3, sends the mail body
to an LLM chat-completions API, and saves the LLM's summary as an HTML report
classified into *AI regulation* (governance / contract / lawsuit) or *AI asset*
(data / model / agent) folders. The repository is organised by development stage
(see [Software Development Artifacts by Stage](#software-development-artifacts-by-stage) below).

## Repository layout

```
01-wireframe/free-llm-api-alternatives.md   notes on free LLM API options
02-spike/
  llm-api/llm-api-unified.php               one PHP endpoint for OpenAI / OpenRouter / Grok (README inside)
  db-explorer/nl2sql2report.php             natural language -> SELECT-only SQL for MariaDB (README inside)
03-poc/
  sensing_webapp_v01 … v27                  successive PoC versions of the sensing web app (v27 is the latest)
  trash/                                    discarded / superseded versions (not maintained)
assets/repo-logo.svg
LICENSE                                     Apache License 2.0
```

### Latest PoC (`03-poc/sensing_webapp_v27`)

| File | Role |
| --- | --- |
| `index.php` | Web UI: mail list with paging (`limit` 5–50), view, LLM analyze, delete; LLM API list management (`action=api_manage/api_new/api_edit/api_save/api_delete`) and prompt editing (`action=prompt/save_prompt`) |
| `imap_client.php` / `pop3_client.php` | Mailbox access; chosen by `DEFAULT_MAIL_PROTOCOL` (`IMAP` default, or `POP3`) |
| `analyzer.php` | Cleans Google Alerts boilerplate, builds the prompt, parses the `META: GROUP=…; CATEGORY=…` line and saves the report |
| `llm_client.php` | cURL call to the active API's chat-completions endpoint |
| `config.php` | Paths (`SAVE_BASE` = `/var/www/html/sensing`, `LOG_DIR`), `.env` reader, API list helpers |
| `utils.php` | Report file naming/routing (`SAVE_BASE/regulation/*`, `SAVE_BASE/asset/*`) and LLM request/response logs |
| `healthcheck.php` | Shows PHP version/extensions and tests the configured mailbox login |
| `llm-api-list.json` | LLM endpoints (`active`, `items[]` with `endpoint`, `model`, `auth_env`, defaults) |
| `prompt.txt` | User prompt sent with each mail body |

## Requirements

- PHP 8 with the `imap`, `curl` and `mbstring` extensions, served by Apache/nginx + PHP-FPM
- Write access for the web server user to `SAVE_BASE` (`/var/www/html/sensing`) and to `llm-api-list.json` / `prompt.txt` if they are edited from the UI
- An LLM API key for each entry in `llm-api-list.json`

## Configuration

`config.php` reads settings from the process environment or from a `.env` file next to
the app (do not commit it; `.env` is in `.gitignore`). Variable names used by v27:

- Mail: `DEFAULT_MAIL_PROTOCOL`, `IMAP_SERVER`, `IMAP_EMAIL`, `IMAP_USER`, `IMAP_PASSWORD`,
  `POP3_SERVER`, `POP3_EMAIL`, `POP3_USER`, `POP3_PASSWORD`, `POP3_RECENT_MODE`, `POP3_GMAIL_RECENT`
- LLM keys: the variable named by each API's `auth_env` in `llm-api-list.json`
  (shipped entries use `OPENROUTER_API_KEY` and `HF_TOKEN`)

## Run

Copy a PoC folder under the web root (for example `/var/www/html/sensing-automation/03-poc/sensing_webapp_v27/`),
create its `.env`, then open `index.php`; open `healthcheck.php` first to confirm the IMAP
extension and mailbox login. For a quick local try with PHP's built-in server:

```bash
php -S localhost:8000 -t 03-poc/sensing_webapp_v27
```

## Checks

There is no automated test suite. Syntax-check the maintained code with:

```bash
for f in 02-spike/*/*.php 03-poc/sensing_webapp_v*/*.php; do php -l "$f"; done
```

Files under `03-poc/trash/` are kept for history only; several of them do not pass `php -l`.

## License

Apache License 2.0 — see [LICENSE](LICENSE).

---

# Software Development Artifacts by Stage

## 1. Introduction

Software development is not simply the process of implementing an idea — it goes through multiple stages such as **idea validation → technical review → architecture establishment → market response → official release**.
Each stage has a different nature and purpose, and the artifacts produced also differ. This document summarizes the representative terms and their meanings, and visually presents the overall flow.

---

## 2. Main: Terminology by Stage

| Term            | Purpose/Focus                  | Characteristics                             | Artifact/Example                     |
| --------------- | ------------------------------ | ------------------------------------------- | ------------------------------------ |
| **Demo**        | Show idea/concept              | Low fidelity is fine, for show              | Click dummy, screen transition video |
| **Wireframe**   | Plan UI structure              | No code, sketch-level                       | Screen layout diagram                |
| **Prototype**   | Validate UX/flow               | Some interactions implemented               | Figma simulation                     |
| **Spike**       | Explore technical uncertainty  | Short-term, lightweight experiment          | Performance test script              |
| **PoC**         | Validate technical feasibility | No consideration of performance/scalability | Apply model to dataset               |
| **Feasibility** | Review execution feasibility   | Analyze technology + cost + risk            | Report/analysis document             |
| **Skeleton**    | Code structure skeleton        | Minimal functionality, only framework       | Directory + API routing              |
| **MVP**         | Market validation              | Only core features work                     | App with ordering/payment            |
| **Alpha**       | Internal testing               | Many bugs, QA-focused                       | In-house version                     |
| **Beta**        | External user feedback         | Main functions complete, unstable           | Closed beta app                      |
| **RC**          | Stabilization before release   | Bug fixes only, feature freeze              | Release Candidate 1                  |
| **GA**          | General availability           | Commercial-level stability                  | Official release in App Store/Play   |

---

## 3. Transition: Flow of Stages

The above stages are not independent; they are connected in a **progressive flow**.
In other words, the process begins with idea validation, moves on to confirming technical feasibility, establishing structure, testing market response, and ultimately achieving commercialization.

**Progression Order:**
Wireframe → Prototype → Demo → Spike/PoC → Feasibility → Skeleton → MVP → Alpha → Beta → RC → GA

---

## 4. Conclusion

In summary, the artifacts produced in each stage of software development are not just jargon — they serve as a **compass that clarifies “what to validate and what artifacts to produce.”**
Understanding this flow helps teams reduce unnecessary trial and error and evolve the product more efficiently.

---

## 5. Visualization (Mermaid Diagram)

```mermaid
flowchart LR
  A[Wireframe] --> B[Prototype]
  B --> C[Demo]
  C --> D[Spike or PoC]
  D --> E[Feasibility]
  E --> F[Skeleton]
  F --> G[MVP]
  G --> H[Alpha]
  H --> I[Beta]
  I --> J[RC]
  J --> K[GA]
```

---
