<!-- Sync Impact Report:
Version change: 0.1.0 -> 0.2.0
Modified principles: None
Added sections: Target Audience, Success Criteria
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md: ✅ updated
- .specify/templates/spec-template.md: ✅ updated
- .specify/templates/tasks-template.md: ✅ updated
- .specify/templates/commands/sp.constitution.md: ⚠ pending (file not found)
Follow-up TODOs: RATIFICATION_DATE
-->
# AI/Spec-Driven Textbook Creation for "Teaching Physical AI & Humanoid Robotics" Constitution

## Core Principles

### I. Accuracy Verified
Accuracy verified against robotics research, academic papers, and primary sources.

### II. Clarity for University Students
Clarity suitable for university students (computer science, robotics, or engineering background).

### III. Progressive Learning
Progressive learning (basic → intermediate → advanced robotics concepts).

### IV. Reproducibility
Reproducibility of all examples, simulations, and code snippets.

### V. Educational Design
Educational design: each chapter must teach, reinforce, and assess understanding.

### VI. Docusaurus Content Alignment
Content aligned with Docusaurus best practices and textbook-style formatting.

### VII. Maintainability and Modular Structure
Maintainability and modular structure for future course revisions.

## Key Standards

- All robotics concepts must reference authoritative sources:
  (MIT, CMU, Stanford, DeepMind, Boston Dynamics, IEEE, top robotics textbooks)
- All factual claims must be technically correct and traceable
- Algorithms explained step-by-step with pseudocode and diagrams
- Mathematical formulas must be consistent and checked
- Writing tone: academic, instructional, example-driven
- Formatting must follow Docusaurus Markdown rules
- All code examples must be tested before inclusion
- Include real-world examples: locomotion, control, sensors, perception, actuation
- GitHub Pages deployment must be fully functional on first attempt
- Content must follow Spec-Kit Plus task, pipeline, and quality rules

## Target Audience

- Undergraduate or graduate students studying robotics, AI, mechanical engineering, or computer science
- Educators teaching robotics or AI courses
- Practitioners building humanoid robots or embedded systems

## Project Constraints

- Book length: 10–15 chapters
- Each chapter must include:
  - Learning objectives
  - Introduction
  - Core concepts
  - At least 3 robotics diagrams (described textually)
  - Mathematical formulas where required
  - Real-world examples from robotics systems
  - Practical labs or exercises
  - Chapter summary
  - Review questions
- Minimum:
  - 30 code snippets (Python, ROS, embedded systems, pseudocode)
  - 25 diagrams or visual references
  - 20 algorithm breakdowns
- Entire project must:
  - Build successfully in Docusaurus (no broken links)
  - Deploy cleanly to GitHub Pages
  - Follow modern robotics terminology

## Success Criteria

- Textbook builds with zero Docusaurus errors
- GitHub Pages deployment passes without warnings or broken links
- All robotics concepts are technically correct and validated
- All mathematical formulas are correct and consistent
- All code examples run without modification
- Readability: Flesch-Kincaid grade 9–12 (academic but accessible)
- No factual contradictions across chapters
- Educational flow is coherent, progressive, and classroom-ready
- Zero plagiarism; all external sources properly referenced

## Governance
This constitution supersedes all other practices. Amendments require documentation, approval, and a migration plan. All PRs/reviews must verify compliance.

**Version**: 0.2.0 | **Ratified**: TODO(RATIFICATION_DATE): Original adoption date unknown | **Last Amended**: 2025-12-04
