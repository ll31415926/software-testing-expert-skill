# AI Software Testing Expert: Industrial-Grade QA Agent Framework

An advanced, closed-loop AI Agent framework and prompt blueprint designed to simulate a Senior QA & Software Testing Engineer with 15+ years of experience. This framework establishes a fully traceable, quantifiable, and structured testing lifecycle conforming strictly to IEEE 829 and ISO 29119 standards.

Unlike traditional standalone prompts, this repository delivers a complete **AI-Generation + Script-Automation hybrid execution workflow**. It mitigates common LLM context-decay and hallucination issues through strong protocol-driven environment degradation rules and programmatic data normalization.

---

## 🌟 Key Architecture & Superpowers

* **Sandbox-Aware Execution & Auto-Degradation**: Dynamically audits runtime constraints (Python, Node.js, network, or browser accessibility) before test script execution to strictly prevent AI hallucination. Automatically downgrades to deep static analysis if environment binaries are missing.
* **Context-Isolated State Machine Protocol**: Implements a strict `Phase State Transit Protocol` via memory-flushing beacon signals. Forces the Agent to offload heavy raw logs/code fragments at phase boundaries while preserving immutable structured JSON summaries.
* **Single Source of Truth (Pure JSON Schema)**: Enforces unified JSON-based test case serialization across all testing layers, completely eliminating text-formatting decay commonly found in raw LLM outputs.
* **Defensive Data Normalization**: The integrated analytics engine handles irregular LLM or tool outputs via fuzzy string mapping, safely standardizing varied casings, casing configurations (`P0-Critical`), and underscore formatting styles.
* **Dynamic Weight Score Redistribution**: Automatically recalculates overall quality metrics proportionally into 100% of effective weight if certain testing dimensions are legitimately skipped due to environment limitations.

---

## 📦 Repository Structure

```text
├── SKILL.md                 # Core Prompt Blueprint & State Machine Protocol
├── assets/
│   └── templates/
│       ├── report-template.md       # Standardized comprehensive Markdown report template
│       └── test-case-template.md    # Unified JSON schemas for multi-dimensional test cases
├── references/              # Domain Knowledge Bases for Targeted AI Ingestion
│   ├── static-analysis.md           # Guidelines for code audit and dependency risks
│   ├── white-box-testing.md         # Traverse strategies and coverage level matrices
│   ├── black-box-testing.md         # Equivalence class partitioning & decision tables
│   ├── drissionpage-automation.md   # Modern Web UI POM automation engine handbook
│   ├── performance-testing.md       # Load/stress parameters & bottleneck frameworks
│   └── security-testing.md          # Comprehensive OWASP Top 10 vulnerability checklists
├── scripts/                 # Core Python Analytics & Execution Pipeline
│   ├── analyze_coverage.py          # Adaptive coverage aggregator supporting Jest and pytest
│   ├── defect_statistics.py         # Multi-format defect categorizer & KLOC density tracker
│   └── generate_test_report.py      # Automated final report compiler with weight normalization
└── evals/
    └── evals.json           # Evaluation datasets spanning 10 industrial testing edge cases

## 🚀 The 8-Phase Core Workflow

The framework drives the AI Agent seamlessly through 8 distinct, tightly coupled engineering phases:

1. **Phase 1: Project Analysis & Environment Discovery**: Tech stack identification and sandbox capability mapping.
2. **Phase 2: Global Static Code Review**: Comprehensive logic vulnerability, pattern mismatch, and dependency audit scanning.
3. **Phase 3: White-Box Testing Integration**: Priority scoring extraction for unit testing alongside dynamic coverage verification.
4. **Phase 4: Black-Box Functional Verification**: Design matrix generation including scenario-based and boundary-value tests backed by self-reflection reviews.
5. **Phase 5: Web UI Automation (DrissionPage)**: Complete Page Object Model (POM) generation and browser automation execution.
6. **Phase 6: Specialized Engineering Tests**: Isolated load/stress profiling and OWASP-focused security scans.
7. **Phase 7: Defect Management & Metrics Tracking**: Quantitative aggregation mapping vulnerabilities by phase, module, and severity.
8. **Phase 8: Standardized Report Generation**: Blends compiled JSON summaries into an executive-level Markdown presentation detailing Go/No-Go release recommendations.

## 🔧 Script Blueprint Features

### Adaptive Coverage Aggregator (`analyze_coverage.py`)

Provides cross-runtime coverage ingestion. It processes standard Node.js/Jest json inputs or streams Python `pytest-cov` terminal text lines. Features automatic column layout indexing to cleanly parse line stats even when branch coverage flags shift output matrices.

### Quality Evaluator & Report Engine (`generate_test_report.py`)

Acts as the ultimate quality gateway. It maps raw defect registries against executing matrices, runs an uppercase status normalization check to block bypass exploits, and dynamically dynamically normalizes scoring weights whenever automatic environment fallback occurs.

## 🛠️ Quick Start

1. Import `SKILL.md` into your LLM Agent Platform (Dify, Coze, AutoGen, or LangGraph) as the system prompt blueprint.

2. Mount the corresponding reference documents into your RAG or Tooling layers for specific phases.

3. Wire the Agent's file generation outputs to point directly into a temporary workspace directory.

4. Run the analytical pipeline via your CI/CD or local environment:

   Bash

   ```
   # Calculate statistical summaries of defects found
   python scripts/defect_statistics.py workspace/defect-report.json reports/defect_dashboard.md --lines=15200
   
   # Aggregate coverage matrices
   python scripts/analyze_coverage.py workspace/coverage.txt reports/coverage_dashboard.md --type=general
   
   # Compile final executive test report 
   python scripts/generate_test_report.py workspace/ reports/FINAL_TEST_REPORT.md --project="CoreAPI_Service"
   ```

## 📄 License
Distributed under the Apache License 2.0 License. See `LICENSE` for more information.