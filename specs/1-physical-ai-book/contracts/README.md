# API Contracts: The Specification-to-Content "Contract"

In this project, there are no traditional external API contracts (like OpenAPI or GraphQL schemas) because it is a content-generation system, not a microservice-based application.

However, a critical "contract" still exists: the one between the **specification files (`*.spec.md`)** and the **AI authoring agent (Gemini CLI)**.

## The Contract

The `.spec.md` and `.spec.yaml` files serve as the formal, machine-readable contract that the AI content generator MUST adhere to.

### **Provider**: The Specification Files
The specs provide the required structure, terminology, concepts, and quality constraints.

### **Consumer**: The AI Authoring Agent (Gemini CLI)
The Gemini CLI consumes the specifications and is obligated to generate Markdown content that strictly complies with the defined contract.

### Schema Enforcement

The "schema" for this contract includes:

1.  **Chapter and Section Structure**: The `chapters.spec.md` dictates the exact order and hierarchy of the book. The AI is not permitted to invent, reorder, or omit sections.
2.  **Key Concepts and Terminology**: If a module spec lists `["Nodes", "Topics", "Services"]` as concepts, the generated content MUST cover these topics and use this exact terminology.
3.  **Content Depth and Tone**: The spec can define the expected depth (e.g., "beginner-friendly," "expert-level") and tone ("formal," "conversational"), which the AI must follow.
4.  **Quality Gates**: The `quality.spec.md` can define rules, such as "all code examples must include comments" or "all acronyms must be defined on first use."

**Validation**: This contract is enforced through automated checks and linting. A CI/CD pipeline can validate the AI-generated Markdown against the rules defined in the specs. If the output does not comply with the "schema" (the spec), the build fails. This ensures that the final book is reliable and true to the original design.
