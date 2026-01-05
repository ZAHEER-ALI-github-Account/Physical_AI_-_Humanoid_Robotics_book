# Tasks: Physical AI & Humanoid Robotics Book

**Input**: Design documents from `specs/1-physical-ai-book/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic Docusaurus structure.

- [X] T001 Initialize a new Docusaurus project in a new `ai-spec-book` directory using `npx create-docusaurus@latest ai-spec-book classic`.
- [X] T002 [P] Create the `spec/` directory inside `ai-spec-book` to hold the specification files.
- [X] T003 [P] Configure the book title and theme in `ai-spec-book/docusaurus.config.js`.
- [X] T004 [P] Update the `ai-spec-book/README.md` with the project overview.
- [X] T005 [P] Add a `.gitignore` file to the `ai-spec-book` directory with standard Node.js and Docusaurus patterns.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define the core specifications that govern all content generation.

**⚠️ CRITICAL**: No content generation can begin until this phase is complete.

- [X] T006 Create the master book specification file at `ai-spec-book/spec/book.spec.yaml`.
- [X] T007 Define the chapter hierarchy and dependencies in `ai-spec-book/spec/chapters.spec.yaml`.
- [X] T008 [P] Define the AI authoring prompts and rules in `ai-spec-book/spec/ai-prompts.spec.yaml`.
- [X] T009 [P] Define the content quality gates and validation rules in `ai-spec-book/spec/quality.spec.yaml`.
- [X] T010 Configure the navigation structure in `ai-spec-book/sidebars.js` to match the `chapters.spec.yaml`.

**Checkpoint**: Foundation ready - content generation can now begin.

---

## Phase 3: User Story 1 - Mastering the Robotic Nervous System (Priority: P1) 🎯 MVP

**Goal**: Generate the first educational module on ROS 2.

**Independent Test**: The generated `module-1-ros2.md` file is present in the `docs/modules/` directory and renders correctly on the Docusaurus site.

### Implementation for User Story 1

- [X] T011 [US1] Create the module specification for ROS 2 at `ai-spec-book/spec/modules/ros2.spec.yaml`.
- [X] T012 [US1] Write a script to use the Gemini CLI to read `ros2.spec.yaml` and generate the content for `ai-spec-book/docs/modules/module-1-ros2.md`.
- [X] T013 [US1] Execute the script to generate the initial draft of the ROS 2 module.
- [X] T014 [US1] Manually review and refine the generated content in `ai-spec-book/docs/modules/module-1-ros2.md` for technical accuracy and clarity.

**Checkpoint**: User Story 1 content is complete and viewable on the local Docusaurus site.

---

## Phase 4: User Story 2 - Simulating Reality with a Digital Twin (Priority: P2)

**Goal**: Generate the second educational module on Simulation.

**Independent Test**: The `module-2-digital-twin.md` file is present and renders correctly.

### Implementation for User Story 2

- [ ] T015 [P] [US2] Create the module specification for Simulation at `ai-spec-book/spec/modules/simulation.spec.yaml`.
- [ ] T016 [US2] Write a script to use the Gemini CLI with `simulation.spec.yaml` to generate the content for `ai-spec-book/docs/modules/module-2-digital-twin.md`.
- [ ] T017 [US2] Execute the script to generate the draft of the Simulation module.
-   [ ] T018 [US2] Manually review and refine the generated content in `ai-spec-book/docs/modules/module-2-digital-twin.md`.

**Checkpoint**: User Story 2 content is complete.

---

## Phase 5: User Story 3 - Deploying a Hardware-Accelerated AI Brain (Priority: P3)

**Goal**: Generate the third educational module on NVIDIA Isaac.

**Independent Test**: The `module-3-isaac.md` file is present and renders correctly.

### Implementation for User Story 3

- [ ] T019 [P] [US3] Create the module specification for NVIDIA Isaac at `ai-spec-book/spec/modules/isaac.spec.yaml`.
- [ ] T020 [US3] Write a script to use the Gemini CLI with `isaac.spec.yaml` to generate the content for `ai-spec-book/docs/modules/module-3-isaac.md`.
- [ ] T021 [US3] Execute the script to generate the draft of the NVIDIA Isaac module.
-   [ ] T022 [US3] Manually review and refine the generated content in `ai-spec-book/docs/modules/module-3-isaac.md`.

**Checkpoint**: User Story 3 content is complete.

---

## Phase 6: User Story 4 - Building a Vision-Language-Action (VLA) Pipeline (Priority: P4)

**Goal**: Generate the fourth educational module on VLA systems.

**Independent Test**: The `module-4-vla.md` file is present and renders correctly.

### Implementation for User Story 4

- [ ] T023 [P] [US4] Create the module specification for VLA at `ai-spec-book/spec/modules/vla.spec.yaml`.
- [ ] T024 [US4] Write a script to use the Gemini CLI with `vla.spec.yaml` to generate the content for `ai-spec-book/docs/modules/module-4-vla.md`.
- [ ] T025 [US4] Execute the script to generate the draft of the VLA module.
-   [ ] T026 [US4] Manually review and refine the generated content in `ai-spec-book/docs/modules/module-4-vla.md`.

**Checkpoint**: All user story content is now complete.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Finalize the project for deployment and evaluation.

- [ ] T027 [P] Perform a final consistency and quality audit across all generated content in the `ai-spec-book/docs/` directory.
- [ ] T028 [P] Add diagrams and code examples to all relevant modules.
- [ ] T029 Configure and enable the Docusaurus search plugin.
- [ ] T030 Create the GitHub Actions workflow file at `ai-spec-book/.github/workflows/deploy.yml` for automated deployment to GitHub Pages.
- [ ] T031 Write the final project report in `ai-spec-book/FINAL_REPORT.md`.

---

## Dependencies & Execution Order

### Phase Dependencies

-   **Setup (Phase 1)**: Must be completed first.
-   **Foundational (Phase 2)**: Depends on Setup. Blocks all User Story phases.
-   **User Stories (Phases 3-6)**: Depend on Foundational phase. Can be executed sequentially or in parallel.
-   **Polish (Phase 7)**: Depends on all User Story phases being complete.

### User Story Dependencies

-   All user stories (US1, US2, US3, US4) are independent of each other and can be worked on in parallel once the Foundational phase is complete.

## Implementation Strategy

### MVP First (User Story 1 Only)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational
3.  Complete Phase 3: User Story 1
4.  **STOP and VALIDATE**: Test that the first module renders correctly and is well-written. This is the first deliverable slice of the book.

### Incremental Delivery

1.  Complete Setup + Foundational.
2.  Add User Story 1 (ROS 2 Module) → Deploy/Demo.
3.  Add User Story 2 (Simulation Module) → Deploy/Demo.
4.  And so on for each module, delivering value incrementally.
