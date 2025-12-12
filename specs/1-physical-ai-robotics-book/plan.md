# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of a comprehensive Docusaurus-based website for the Physical AI & Humanoid Robotics textbook. It covers custom homepage generation, Docusaurus theme and structure customization, documentation architecture, and GitHub Pages deployment. The goal is to create a branded, navigable online textbook experience beyond just content generation.

## Technical Context

**Language/Version**: TypeScript, JavaScript (React), Python 3.8+ (for code examples)
**Primary Dependencies**: Docusaurus 3.x, React, Node.js, npm, ROS 2 (Humble/Iron), Unity Robotics Hub, NVIDIA Isaac Sim/ROS
**Storage**: Local filesystem (MDX, SVG, code files)
**Testing**: Docusaurus build process, manual review of generated content
**Target Platform**: Web (Static site hosted on GitHub Pages)
**Project Type**: Web application (Docusaurus static site)
**Performance Goals**: Fast page load times, responsive design for various devices
**Constraints**: Docusaurus theme limitations, GitHub Pages deployment constraints
**Scale/Scope**: Educational textbook for university students, covering Physical AI & Humanoid Robotics. Approximately 14 weeks of content across 5 modules, with code examples, diagrams, and lab exercises.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

[Gates determined based on constitution file]

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
physical-ai-robotics-book/
├── .docusaurus/             # Docusaurus internal files
├── blog/                    # Blog posts (optional)
├── docs/                    # Markdown files for book content
│   ├── assets/              # Images, diagrams, etc.
│   │   └── diagrams/        # SVG diagrams
│   ├── code/                # Code examples
│   │   ├── isaac/
│   │   ├── ros2/
│   │   ├── unity/
│   │   └── vla/
│   ├── lab-exercises/       # Lab exercise MDX files
│   ├── modules/             # Main book modules
│   │   ├── introduction/
│   │   ├── ros2/
│   │   ├── gazebo-unity/
│   │   ├── nvidia-isaac/
│   │   └── vla-capstone/
│   ├── glossary.md          # Glossary of terms
│   ├── references.md        # IEEE-style references
│   └── intro.md             # Placeholder intro page
├── src/                     # React components, custom pages, CSS
│   ├── css/                 # Custom CSS
│   └── pages/               # React pages
│       └── index.js (or .tsx) # Custom homepage
├── static/                  # Static assets (favicon, images for homepage)
├── docusaurus.config.ts     # Docusaurus configuration
├── sidebars.ts              # Sidebar navigation configuration
├── package.json             # Project dependencies and scripts
└── README.md                # Project README
```

### Source Code (repository root)
```text
physical-ai-robotics-book/
├── .docusaurus/             # Docusaurus internal files
├── blog/                    # Blog posts (optional)
├── docs/                    # Markdown files for book content
│   ├── assets/              # Images, diagrams, etc.
│   │   └── diagrams/        # SVG diagrams
│   ├── code/                # Code examples
│   │   ├── isaac/
│   │   ├── ros2/
│   │   ├── unity/
│   │   └── vla/
│   ├── lab-exercises/       # Lab exercise MDX files
│   ├── modules/             # Main book modules
│   │   ├── introduction/
│   │   ├── ros2/
│   │   ├── gazebo-unity/
│   │   ├── nvidia-isaac/
│   │   └── vla-capstone/
│   ├── glossary.md          # Glossary of terms
│   ├── references.md        # IEEE-style references
│   └── intro.md             # Placeholder intro page
├── src/                     # React components, custom pages, CSS
│   ├── css/                 # Custom CSS
│   └── pages/               # React pages
│       └── index.js (or .tsx) # Custom homepage
├── static/                  # Static assets (favicon, images for homepage)
├── docusaurus.config.ts     # Docusaurus configuration
├── sidebars.ts              # Sidebar navigation configuration
├── package.json             # Project dependencies and scripts
└── README.md                # Project README
```

**Structure Decision**: The Docusaurus project is located within the `physical-ai-robotics-book/` subdirectory. This structure separates the Docusaurus website from the root project files and provides a clear organization for documentation, code examples, labs, and custom UI components.

## Custom Homepage Generation

**Objective**: Replace the default Docusaurus homepage with a custom, branded homepage.

**Details**:
- Create `physical-ai-robotics-book/src/pages/index.js` (or `.tsx`).
- **Homepage Content**:
    -   **Title**: “Physical AI & Humanoid Robotics”
    -   **Subtitle**: “A Spec-Driven Textbook for Embodied Intelligence, Humanoid Robots, and AI-Powered Robotics”
    -   **Hero Section**:
        -   Headline: "Physical AI & Humanoid Robotics"
        -   Sub-headline: "A Spec-Driven Textbook for Embodied Intelligence, Humanoid Robots, and AI-Powered Robotics"
        -   Call to Action (CTA) Button: "Start Reading" linking to `/docs/introduction`.
    -   **Feature Sections (cards/blocks)**:
        -   ROS 2 Fundamentals
        -   Gazebo & Unity Simulation
        -   NVIDIA Isaac AI Robot Platform
        -   Vision-Language-Action Systems
    -   **Course Overview Section**: Summarize the textbook's scope, target audience, and learning approach.
    -   **Author & Project Information Section**: Brief details about the author(s) and the project's goals.
    -   **Links**:
        -   Link to GitHub Repository.
        -   Placeholder for Deployed GitHub Pages link.

## Docusaurus Theme and Structure Requirements

**Objective**: Customize Docusaurus theme elements and navigation to enhance user experience and reflect course structure.

**Details**:
- **Navbar Customization**:
    -   Display links to main book modules (Introduction, ROS 2, Gazebo & Unity, NVIDIA Isaac, VLA & Capstone).
    -   Consider adding a "GitHub" link.
- **Footer Customization**:
    -   Include course-related links (e.g., copyright, privacy policy, contact if applicable).
- **Cross-linking between Chapters**:
    -   Ensure `sidebars.ts` is configured to define the navigation order and hierarchy of book modules and chapters.
    -   Utilize MDX linking within content files to connect related concepts and labs.
- **Clean Build**:
    -   The project must build cleanly with `npm run build`, resolving any warnings or errors.

## Documentation Architecture

**Objective**: Define a clear and consistent file structure for all documentation content within Docusaurus.

**Details**:
- **Root `docs/` Structure**:
    -   `/docs/introduction/`: Introduction module content.
    -   `/docs/modules/ros2/`: ROS 2 Fundamentals module content.
    -   `/docs/modules/gazebo-unity/`: Gazebo & Unity Simulation module content.
    -   `/docs/modules/nvidia-isaac/`: NVIDIA Isaac AI Robot Platform module content.
    -   `/docs/modules/vla-capstone/`: Vision-Language-Action Systems & Capstone module content.
    -   `/docs/lab-exercises/`: All lab exercises (e.g., `ros2-communication-patterns.mdx`).
    -   `/docs/code/`: Organized code examples mirroring the module structure.
    -   `/docs/assets/diagrams/`: All SVG diagrams.
    -   `/docs/glossary.md`: Glossary of terms.
    -   `/docs/references.md`: IEEE-style references.
- **Navigation Order (`sidebars.ts`)**:
    -   Define a hierarchical sidebar navigation that logically follows the textbook's progression:
        -   Introduction
        -   ROS 2 Fundamentals
        -   Simulate Humanoid Robots with Gazebo & Unity
        -   Develop AI-Robot Brain with NVIDIA Isaac
        -   Implement Autonomous Humanoid Behavior (VLA & Capstone)
        -   Lab Exercises (potentially a separate collapsible section)
        -   Glossary
        -   References

## Deployment Requirements

**Objective**: Plan for seamless deployment of the Docusaurus website to GitHub Pages.

**Details**:
- **GitHub Pages Configuration**:
    -   Update `physical-ai-robotics-book/docusaurus.config.ts` with necessary GitHub Pages settings:
        -   `organizationName`: Your GitHub username or organization name.
        -   `projectName`: Your GitHub repository name.
        -   `baseUrl`: Base URL for the site (e.g., `'/physical-ai-robotics-book/'` if hosted at `https://<username>.github.io/physical-ai-robotics-book/`).
    -   Ensure the `deploy` script in `package.json` is correctly configured for GitHub Pages (e.g., `docusaurus deploy`).
- **Repository URL**:
    -   The GitHub repository where the project is hosted.
- **`baseUrl` Setup**:
    -   Confirm that `baseUrl` in `docusaurus.config.ts` is correctly set to prevent broken links in the deployed site.

## Complete placeholder content in intro, glossary, and references

**Objective**: Replace placeholder files (`introduction.md`, `glossary.md`, `references.md`) with full textbook-quality content.

**Details**:
- Replace `physical-ai-robotics-book/docs/introduction.md` placeholder ("Introduction to Physical AI") with a complete, multi-section academic introduction aligned with book specifications, including learning objectives, historical context, and an overview of Physical AI and Humanoid Robotics.
- Replace `physical-ai-robotics-book/docs/glossary.md` placeholder with a full A-Z glossary containing all key terms used across the textbook (minimum 150–300 terms), with clear definitions and cross-references.
- Replace `physical-ai-robotics-book/docs/references.md` placeholder with complete IEEE-style citations for all referenced studies, books, standards, research papers, and online resources, organized by type or appearance.
- Ensure all replacements follow Docusaurus formatting conventions (e.g., using Markdown/MDX for content, correct linking syntax) and maintain internal consistency with the rest of the book's style and tone.
- Add cross-link references where appropriate (e.g., glossary terms linked to their first appearance in chapters, references cited throughout content using Docusaurus linking features).
