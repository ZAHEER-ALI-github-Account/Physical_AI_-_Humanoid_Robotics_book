# Research: Best Practices for a Spec-Driven AI-Authored Book

This document outlines the research and decisions made for the technology stack and workflow.

### Decision: Use Docusaurus for Documentation Website

-   **Rationale**: Docusaurus is a modern static site generator built with React, specifically designed for content-heavy documentation sites. It provides excellent features out-of-the-box, such as versioning, search, and theming. Its use of MDX allows for interactive components within the documentation, which is ideal for a technical curriculum.
-   **Alternatives Considered**:
    -   **GitBook**: A strong alternative, but Docusaurus offers more customization and is open-source, aligning better with the project's ethos.
    -   **Jekyll/Hugo**: While fast and popular, they are less suited for the complex, structured documentation required for this project compared to Docusaurus.

### Decision: Employ Spec-Kit Plus for Governance

-   **Rationale**: Spec-Kit Plus provides the framework for a "specification as code" approach. By defining the book's structure, rules, and quality gates in machine-readable YAML/Markdown files, we ensure that the AI-generated content is consistent, reliable, and auditable. This aligns perfectly with the project's core philosophy.
-   **Alternatives Considered**:
    -   **Manual Governance**: Relying on manual review and style guides is error-prone, slow, and does not scale well with AI-driven content generation.

### Decision: Use Gemini CLI for AI Authoring

-   **Rationale**: The Gemini CLI is a powerful tool for interacting with large language models programmatically. It can be scripted to read from the spec files and generate content section-by-section, ensuring the AI adheres strictly to the defined structure. This makes the AI a controlled "implementer" rather than a free-form "creator."
-   **Alternatives Considered**:
    -   **Web UI-based Generation**: Using a web interface for prompting is not reproducible or scalable. A CLI-based approach is essential for an automated, spec-driven workflow.

### Decision: Deploy via GitHub Pages

-   **Rationale**: GitHub Pages offers free, reliable hosting for static sites directly from a GitHub repository. Combined with GitHub Actions, it provides a seamless CI/CD pipeline for automatically building and deploying the Docusaurus site whenever the main branch is updated. This is the most efficient and cost-effective solution for this project.
-   **Alternatives Considered**:
    -   **Vercel/Netlify**: While powerful, they are not necessary for this project, as GitHub Pages provides all the required functionality for free.
