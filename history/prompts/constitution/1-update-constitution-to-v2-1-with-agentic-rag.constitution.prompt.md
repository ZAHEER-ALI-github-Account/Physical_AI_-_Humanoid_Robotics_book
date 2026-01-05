---
id: 1
title: Update Constitution to v2.1 with Agentic RAG
stage: constitution
date: 2026-01-03
surface: agent
model: gemini-pro
feature: none
branch: master
user: Zaheer ali
command: /sp.constitution
labels: [constitution, architecture, rag]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

/sp.constitution This updated **Technical Constitution (Version 2.1)** introduces a more rigorous architectural framework, specifically focusing on **Agentic RAG**, **Data Sovereignty**, and **Observability**—the three pillars of production AI in 2026.

---

# 📜 Unified AI Book Project – Technical Constitution (v2.1)

## 1. Preamble & Governance

This Constitution is the **Authoritative Source of Truth (ASoT)**. It transitions the project from a "linear AI-generated book" to a **Self-Evolving Knowledge Graph**. All architectural decisions must satisfy the **Rule of Three**: Scalability, Grounding, and Spec-Adherence.

---

## 2. Advanced System Architecture (The "Brain" & "Nervous System")

### 2.1 Agentic Orchestration Layer

Instead of simple linear calls, we utilize a **Multi-Agent Supervisor Pattern**:

* **The Orchestrator:** (Claude 4 / Gemini 3.5) Routes tasks to specialized agents.
* **The Verifier:** A separate "adversarial" agent that cross-checks LLM outputs against the **Book Spec** and **Fact-Base**.
* **The Weaver:** Merges RAG context with user profile data to ensure the narrative voice is consistent yet personalized.

### 2.2 Data & Retrieval (Advanced RAG)

* **Hybrid Search v2:** Integration of **Sparse (BM25)** and **Dense (Vector)** retrieval, unified by **Reciprocal Rank Fusion (RRF)**.
* **Knowledge Graph (KG) Augmentation:** Use **Neo4j** or **SurrealDB** to map relationships between technical concepts, preventing "hallucinated connections."
* **Semantic Cache:** Cache LLM responses for common queries using **Redis** to reduce latency and API costs by up to 40%.

---

## 3. Technology Stack (2026 Optimized)

| Layer | Technology | Rationale |
| --- | --- | --- |
| **Framework** | **Docusaurus 3.x + MDX 3** | Best-in-class DX; native support for interactive React components in docs. |
| **Intelligence** | **Claude 4 (Writing) / Gemini 3 Pro (Multilingual)** | Claude for nuanced logic; Gemini for massive context window and translation. |
| **State/Vector** | **Pinecone Serverless + Neon Postgres** | Decouples vector search from relational user data for GDPR/SOC2 compliance. |
| **Backend** | **FastAPI (Python 3.13+)** | Native support for Task Groups and improved async performance. |
| **Auth** | **Clerk** | Managed user sessions, metadata for personalization, and secure MFA. |
| **Observability** | **LangSmith / Arize Phoenix** | Essential for tracking RAG drift and "Faithfulness" scores. |

---

## 4. Spec-Driven Development (The "Blueprint")

No content exists without a **Spec-Parent**.

1. **Level 0 (Meta):** The Project Constitution.
2. **Level 1 (Structural):** YAML-defined Book Architecture (Dependency maps of chapters).
3. **Level 2 (Atomic):** Section Specs (LLM instructions, required code snippets, vocabulary constraints).
4. **Validation:** CI/CD fails if the generated Markdown deviates from the **JSON Schema** of the spec.

---

## 5. Personalization & Multilingual 2.0

### 5.1 Dynamic Context Injection

The system doesn't just "rewrite" text; it **re-assembles** it.

* **The Profile Vector:** A user's skill level and past interactions are converted into a "Preference Vector."
* **Just-In-Time (JIT) Translation:** Technical terms are locked in a **Glossary.json**. The translation agent is forbidden from translating "Kubernetes" or "Prompt Injection" into Urdu unless defined in the glossary.

---

## 6. The RAG "Bill of Rights" (Strict Policy)

* **Attribution:** Every AI-generated paragraph must include a `data-source` metadata tag.
* **Strict Grounding:** If the information is not in the `docs/` folder, the agent must reply: *"This falls outside the project's current scope."*
* **Privacy:** No user-identifiable information (PII) is ever passed to the LLM's training cycle (Opt-out by default).

---

## 7. Operational Excellence & Scoring

To reach **Level 3 (Production-Grade)**, the system must maintain these KPIs:

* **Faithfulness Score:** > 0.95 (Measuring how well the RAG stays within the text).
* **Latency (TTFT):** < 400ms for streamed responses.
* **Spec Adherence:** 100% (Verified via automated linting).

---

## 8. Final Declaration

This project is not a static document; it is a **Technical Organism**. By adhering to this Constitution, we ensure the project remains modular, highly intelligent, and inherently trustworthy.

## Response snapshot

I have updated the project's constitution to version 2.1 as you requested. I replaced the previous generic template with the detailed content you provided, ensuring it includes a Sync Impact Report and appropriate versioning information. I also verified that no other files in the project required immediate updates for consistency.

## Outcome

- ✅ Impact: Updated the project constitution to version 2.1, introducing a new architectural framework.
- 🧪 Tests: none
- 📁 Files: 1 file modified
- 🔁 Next prompts: none
- 🧠 Reflection: The new constitution is highly specific and provides a strong foundation for the project's technical direction.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): none
