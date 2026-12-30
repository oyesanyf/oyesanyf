# 🛡️ Femi Oyesanya (@oyesanyf)
> **Security Professional · Detection Engineer · AI Systems, Formal Verification & AppSec Architect**

<p align="left">
  <a href="https://femi.oyesanya.io"><img src="https://img.shields.io/badge/Portfolio-femi.oyesanya.io-f97316?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <a href="https://github.com/oyesanyf?tab=followers"><img src="https://img.shields.io/github/followers/oyesanyf?label=Followers&style=for-the-badge&logo=github&color=0ea5e9" alt="Followers" /></a>
  <a href="https://github.com/oyesanyf?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https://api.github.com/users/oyesanyf&query=$.public_repos&label=Public%20Repos&style=for-the-badge&color=6366f1" alt="Public Repos" /></a>
  <a href="https://github.com/oyesanyf/LeanGate"><img src="https://img.shields.io/badge/Formal%20Verification-Lean%204.36%20%7C%20Cedar%20%7C%20Z3-8b5cf6?style=for-the-badge&logo=shield&logoColor=white" alt="Formal Verification" /></a>
  <a href="https://github.com/oyesanyf/OshoosiClaw"><img src="https://img.shields.io/badge/CI%20Security-RAPTOR%20SAST%20%2B%20Branch%20Protection-10b981?style=for-the-badge&logo=githubactions&logoColor=white" alt="RAPTOR Security CI" /></a>
</p>

---

### ⚡ About Me
Independent security researcher and systems architect building **formally verified AI agent containment runtimes**, **autonomous security/protocol discovery swarms**, and **local-first native Rust software**.

- 🛡️ **AI Agent Security & EDR:** Pre-execution OS kernel containment (Windows Ring-0/WFP/AppContainer, Linux eBPF/Landlock/seccomp, macOS Seatbelt/pf), AWS Cedar policy enforcement, MITRE ATT&CK v19.2 validation, and live micropatch shields.
- 📐 **Formal Verification & AppSec:** Fail-closed Lean 4.36.0 theorem proving, Z3 SMT / Kani harnesses, RAPTOR SAST/PQC/SCA gates, and IDE security tooling across every repository.
- 🤖 **AI Systems & Autonomous Research:** Multi-model local LLM orchestration, cross-lingual safety alignment & mechanistic interpretability, clinical PHI redaction, and autonomous scientific discovery (HEP neutrino physics & exoplanet transits).
- 🌐 **Website:** [femi.oyesanya.io](https://femi.oyesanya.io)

---

### 📊 Live GitHub Telemetry & Recent Activity
<sub>Auto-refreshed every 6 hours directly from the GitHub GraphQL & REST APIs via GitHub Actions (self-hosted, zero third-party widget downtime).</sub>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/metrics-light.svg" />
    <img src="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/metrics-dark.svg" alt="Live GitHub Telemetry for @oyesanyf" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/languages-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/languages-light.svg" />
    <img src="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/languages-dark.svg" alt="Live Language Distribution for @oyesanyf" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/activity-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/activity-light.svg" />
    <img src="https://raw.githubusercontent.com/oyesanyf/oyesanyf/dynamic-assets/activity-dark.svg" alt="Live Recently Active Repositories and Shipped PRs for @oyesanyf" width="100%" />
  </picture>
</p>

---

### 🛡️ AI Agent Containment, EDR & Autonomous Security

| Project | Description | Stack | Live Status |
| :--- | :--- | :--- | :--- |
| [**AgentOctopus**](https://github.com/oyesanyf/AgentOctopus) | Single-binary Rust deterministic AI agent containment runtime enforcing RT-ASP sanitizers, AWS Cedar v4.13 PARC policy, Wasmtime capability sandboxing, native OS kernel sandboxes (Landlock/seccomp, AppContainer, Seatbelt), Cross-OS Shirudo live-micropatch shield, Lean 4 & Kani formal proofs, and offline R8 latent shield calibration. | `Rust`, `Lean 4`, `Cedar`, `Wasmtime`, `Kani` | [![RAPTOR](https://github.com/oyesanyf/AgentOctopus/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/AgentOctopus/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/AgentOctopus?style=flat-square&label=updated)](https://github.com/oyesanyf/AgentOctopus/commits) |
| [**OshoosiClaw**](https://github.com/oyesanyf/OshoosiClaw) | Autonomous decentralized Endpoint Detection & Response (EDR) and 7-Ring Cedar AI agent containment mesh combining pre-execution kernel blocking (Windows Ring-0 / Linux eBPF), TPM 2.0 attestation, post-quantum P2P consensus, and binary reverse engineering. | `Rust`, `eBPF / ETW`, `YARA`, `Cedar`, `Python` | [![CI](https://github.com/oyesanyf/OshoosiClaw/actions/workflows/ci.yml/badge.svg)](https://github.com/oyesanyf/OshoosiClaw/actions/workflows/ci.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/OshoosiClaw?style=flat-square&label=updated)](https://github.com/oyesanyf/OshoosiClaw/commits) |
| [**KillSwitch**](https://github.com/oyesanyf/killswitch) | Zero-dependency Agentic EDR & Runtime Governance Kill-Switch enforcing pre-actuation AI governance (Google CAGE / APC), recursive Harness2 & Epistemic Gate, sub-microsecond OpenTelemetry DLP egress blocking, and OS kernel isolation (WFP, `/dev/pf`, Landlock). | `Rust`, `WFP`, `Landlock`, `OpenTelemetry` | [![RAPTOR](https://github.com/oyesanyf/killswitch/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/killswitch/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/killswitch?style=flat-square&label=updated)](https://github.com/oyesanyf/killswitch/commits) |
| [**RFCHunt**](https://github.com/oyesanyf/rfchunt) | Specification-driven autonomous protocol research swarm and differential buffer ruler orchestrated via LangGraph with RuntimeFidelityGate, Z3 WHATWG URL normalization oracle, Lean 4.36.0 Lake proofs, and local autoresearch detector ratchets. | `Python`, `Lean 4`, `Z3`, `LangGraph`, `PQC` | [![RAPTOR](https://github.com/oyesanyf/rfchunt/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/rfchunt/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/rfchunt?style=flat-square&label=updated)](https://github.com/oyesanyf/rfchunt/commits) |
| [**LeanGate**](https://github.com/oyesanyf/LeanGate) | Fail-closed Rust-to-Lean 4.36.0 formal verification gatekeeper, Bend/Rattle/Python verifier, security scanner, stdio MCP server, and reusable GitHub Action deployed across repositories. | `Rust`, `Lean 4`, `MCP`, `GitHub Actions` | [![RAPTOR](https://github.com/oyesanyf/LeanGate/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/LeanGate/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/LeanGate?style=flat-square&label=updated)](https://github.com/oyesanyf/LeanGate/commits) |
| [**RedactX**](https://github.com/oyesanyf/RedactX) | Calibrated, single-pass clinical PHI / PII detector and exact span localizer fine-tuned via LoRA on Google's VaultGemma-1B, achieving 99.28% HIPAA Safe Harbor recall on Harvard n2c2 2014 EHR notes without generative hallucination. | `Python`, `PyTorch`, `VaultGemma-1B`, `LoRA` | [![RAPTOR](https://github.com/oyesanyf/RedactX/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/RedactX/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/RedactX?style=flat-square&label=updated)](https://github.com/oyesanyf/RedactX/commits) |
| [**Edrtest**](https://github.com/oyesanyf/Edrtest) | Automated MITRE ATT&CK v19.2 & Atomic Red Team EDR telemetry validation framework verifying Windows Event 4688/Sysmon/ETW coverage across Defender, CrowdStrike, and SentinelOne. | `Python`, `MITRE ATT&CK`, `Sysmon`, `ETW` | [![RAPTOR](https://github.com/oyesanyf/Edrtest/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/Edrtest/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/Edrtest?style=flat-square&label=updated)](https://github.com/oyesanyf/Edrtest/commits) |

---

### 🤖 AI Systems, Alignment & Autonomous Discovery

| Project | Description | Stack | Live Status |
| :--- | :--- | :--- | :--- |
| [**ModelFusion**](https://github.com/oyesanyf/ModelFusion) | Open-weight compound intelligence runtime uniting Master CLI, HugOS IDE (sub-8ms ReST-RL preemption & 24/7 `@director`), AI-native Chromium browser, 173-tool Universal MCP Server, LeanGate policy gates, and ACDSO Pareto AutoML. | `Rust`, `Python`, `JavaScript`, `MCP`, `CDP` | [![RAPTOR](https://github.com/oyesanyf/ModelFusion/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/ModelFusion/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/ModelFusion?style=flat-square&label=updated)](https://github.com/oyesanyf/ModelFusion/commits) |
| [**QuorumRAG**](https://github.com/oyesanyf/QuorumRAG) | Local-first peer-to-peer agentic RAG & RLM daemon with hybrid LanceDB + Tantivy BM25 search, 100% verbatim citation grounding, Ed25519 `libp2p` mesh scatter-gather, three-engine HIPAA/PII airlock DLP, and autonomous retrieval/RRF ratcheting. | `Rust`, `LanceDB`, `Tantivy`, `libp2p`, `Ollama` | [![RAPTOR](https://github.com/oyesanyf/QuorumRAG/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/QuorumRAG/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/QuorumRAG?style=flat-square&label=updated)](https://github.com/oyesanyf/QuorumRAG/commits) |
| [**ACDSO**](https://github.com/oyesanyf/acdso) | Risk-optimized multi-objective AutoML & 24/7 autonomous scientific discovery swarm combining CERN MINERvA ROOT6/MAT neutrino physics, NASA TESS exoplanet transit hunting, zero-Mathlib Lean 4 ML proofs, and formally verified Autoresearch. | `Python`, `Rust`, `Lean 4`, `C++17 / ROOT6`, `MCP` | [![RAPTOR](https://github.com/oyesanyf/acdso/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/acdso/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/acdso?style=flat-square&label=updated)](https://github.com/oyesanyf/acdso/commits) |
| [**ArXiv-to-Code**](https://github.com/oyesanyf/arxiv-to-code) | Autonomous arXiv & repo discovery, 3-class Google LangExtract character-span grounding, Paper-to-Code synthesis, Next-Gen RL (DAPO/Dr.GRPO/RSIPO), Lean 4.36.0 Lake proofs, and a 16-tool MCP server. | `Python`, `Rust`, `Lean 4`, `LangExtract`, `MCP` | [![RAPTOR](https://github.com/oyesanyf/arxiv-to-code/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/arxiv-to-code/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/arxiv-to-code?style=flat-square&label=updated)](https://github.com/oyesanyf/arxiv-to-code/commits) |
| [**Ìwà Pẹ̀lẹ́ (`iwapele`)**](https://github.com/oyesanyf/iwapele) | Cross-cultural relational alignment & safety reconstruction research implementing stewardship-gated RL (Èṣù-GRPO), Tier 1–3 mechanistic interpretability (`MI-01–MI-08`), and Lean 4-proved two-plane Recursive Self-Defense (`RSD-01–RSD-08`). | `Python`, `PyTorch`, `Lean 4`, `LoRA`, `GRPO` | [![RAPTOR](https://github.com/oyesanyf/iwapele/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/iwapele/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/iwapele?style=flat-square&label=updated)](https://github.com/oyesanyf/iwapele/commits) |
| [**Mechanistic Interpretability**](https://github.com/oyesanyf/Mechanistic_Interpretability) | Cross-lingual LLM safety alignment & mechanistic interpretability audit probing safety circuit fragility across African languages (Yoruba, Igbo, Hausa, Swahili) vs. English via layer activation patching and causal interventions. | `Python`, `PyTorch`, `Transformers`, `Gemma-2` | [![RAPTOR](https://github.com/oyesanyf/Mechanistic_Interpretability/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/Mechanistic_Interpretability/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/Mechanistic_Interpretability?style=flat-square&label=updated)](https://github.com/oyesanyf/Mechanistic_Interpretability/commits) |

---

### 🏗️ Native Rust Applications & Community Tools

| Project | Description | Stack | Live Status |
| :--- | :--- | :--- | :--- |
| [**BuilderCost Studio**](https://github.com/oyesanyf/BuilderCost) | 100% native Rust + Lean 4 (`v4.36.0`, zero `sorry`) formally verified building construction cost estimator with parallel PDF blueprint enhancement, Room Coding, live global pricing, 9-sheet Excel reports, Continuous RL, and signed Windows Service MSI. | `Rust`, `Lean 4`, `Axum`, `SQLite`, `WiX v5` | [![RAPTOR](https://github.com/oyesanyf/BuilderCost/actions/workflows/raptor-security-ci.yml/badge.svg)](https://github.com/oyesanyf/BuilderCost/actions/workflows/raptor-security-ci.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/BuilderCost?style=flat-square&label=updated)](https://github.com/oyesanyf/BuilderCost/commits) |
| [**Cook County Release Monitor**](https://github.com/oyesanyf/CookJailRelease) | Independent, privacy-first cross-platform (Android signed APK, iOS IPA, native Rust Windows Service MSI, universal SwiftUI macOS DMG) Cook County discharge queue monitor with 2-way offline Bluetooth chat for community volunteers. | `Kotlin`, `SwiftUI`, `Rust`, `Bluetooth LE` | [![RAPTOR](https://github.com/oyesanyf/CookJailRelease/actions/workflows/raptor-security.yml/badge.svg)](https://github.com/oyesanyf/CookJailRelease/actions/workflows/raptor-security.yml) [![Last Commit](https://img.shields.io/github/last-commit/oyesanyf/CookJailRelease?style=flat-square&label=updated)](https://github.com/oyesanyf/CookJailRelease/commits) |

---

### 🌐 Open-Source Contributions & Security Advisories

| Repository | Contribution | Highlights |
| :--- | :--- | :--- |
| [**google/cybernetic-agent-governance-engine**](https://github.com/google/cybernetic-agent-governance-engine) | [**PR #743**](https://github.com/google/cybernetic-agent-governance-engine/pull/743) *(Merged)* | Designed fail-closed Layer 1 NIST SC-7 workload quarantine enforcement (`quarantine_guard.py`, `probe_workload_quarantine()`) with verified Linkerd mTLS identities, KMS-signed refusal receipts, and `503`/`413` guards; adopted across all 6 gateway surfaces in [**PR #848**](https://github.com/google/cybernetic-agent-governance-engine/pull/848). |
| [**google/cybernetic-agent-governance-engine**](https://github.com/google/cybernetic-agent-governance-engine) | [**GHSA-797p-rrgm-4p56**](https://github.com/google/cybernetic-agent-governance-engine/security/advisories/GHSA-797p-rrgm-4p56) + 3 Accepted Advisories | Credited in `SECURITY.md` for published High-severity advisory `GHSA-797p-rrgm-4p56` (CVSS 7.6, fixed in `#813`), plus 3 additional accepted & remediated vulnerability disclosures via GitHub Private Vulnerability Reporting. |
| [**google/agentmesh**](https://github.com/google/agentmesh) | [**PR #887**](https://github.com/google/agentmesh/pull/887) *(Merged)* | Contributed a Wasmtime capability-based sandbox example and documentation demonstrating isolated agent execution on AgentMesh under dedicated per-sandbox cryptographic identity (closes `#886`). |

---

### 🛠️ Technical Arsenal

```yaml
AI Agent Security & Governance:
  - OS Kernel Containment: Windows Ring-0 / WFP / AppContainer, Linux eBPF / Landlock / seccomp, macOS Seatbelt / pf
  - Policy & Formal Verification: Lean 4.36.0 (Lake), AWS Cedar, Z3 SMT, Kani, OPA Rego, Google CAGE / AgentMesh
  - Autonomous AppSec CI: RAPTOR (SAST + PQC Crypto + SCA), Semgrep, CodeQL, OSV-Scanner, Trivy, CycloneDX SBOM

Detection Engineering & SecOps:
  - MITRE ATT&CK Enterprise Matrix (v19.2) & Atomic Red Team Validation (1,587+ Windows Tests)
  - EDR / XDR Telemetry: Defender for Endpoint, CrowdStrike, SentinelOne, Sysmon, ETW 4688, KQL, YARA-X

AI Systems & Engineering Stack:
  - Languages: Rust, Python 3.12+, TypeScript / JavaScript, Lean 4, Kotlin, Swift, C++17, PowerShell
  - AI / ML: PyTorch, LoRA / PEFT, GRPO / RLVR, LangGraph, Ollama, LanceDB, Tantivy, MCP Servers
  - Packaging & Infra: WiX v5 Signed MSIs, macOS Universal DMGs, Docker, GitHub Actions, libp2p
```

---

<p align="center">
  <b>Let's Connect:</b> <a href="https://femi.oyesanya.io">Website</a> · <a href="https://github.com/oyesanyf">GitHub</a> · <sub>Telemetry cards auto-updated every 6h via <a href="https://github.com/oyesanyf/oyesanyf/actions/workflows/update-profile.yml">GitHub Actions</a></sub>
</p>
