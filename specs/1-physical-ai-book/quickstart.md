# Quickstart Guide: AI-Driven Book Generation

This guide provides the basic steps to set up the Docusaurus project and run it locally.

## Prerequisites

-   Node.js (v18 or later)
-   npm or yarn

## 1. Initialize Docusaurus Site

First, we need to create a new Docusaurus site. This project will be named `ai-spec-book`.

```bash
npx create-docusaurus@latest ai-spec-book classic
```

This will create a new directory `ai-spec-book` with a standard Docusaurus project structure.

## 2. Project Structure Setup

Navigate into the new directory:
```bash
cd ai-spec-book
```

Create the `spec/` directory at the root of this new project. This is where the "source of truth" specifications will live, separate from the `docs/` directory that Docusaurus uses for content.

```bash
mkdir spec
```

Your initial project structure should look like this:
```
ai-spec-book/
├── docs/
├── src/
├── spec/      <-- Your spec files go here
├── docusaurus.config.js
└── package.json
```

## 3. Local Development

To start the Docusaurus development server, run the following command from the `ai-spec-book` directory:

```bash
npm run start
```
or
```bash
yarn start
```

This will launch a local development server and open up a browser window. Most changes are reflected live without having to restart the server. The site will be available at `http://localhost:3000`.

## 4. AI Content Generation Workflow (Conceptual)

1.  **Define Specs**: Populate the `spec/` directory with your `book.spec.yaml`, `chapters.spec.yaml`, etc.
2.  **Run AI Author**: Execute your Gemini CLI scripts.
3.  **Generate Content**: The scripts will read the specs and generate `.md` files inside the `docs/` directory.
4.  **View Changes**: The Docusaurus dev server will automatically reload, and you will see the newly generated chapters appear in the sidebar and on the site.
