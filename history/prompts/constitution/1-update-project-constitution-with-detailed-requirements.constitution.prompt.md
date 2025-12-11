---
id: 1
title: Update Project Constitution with Detailed Requirements
stage: constitution
date: 2025-12-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: "/sp.constitution"
labels: ["constitution", "update", "requirements"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
---

## Prompt

Project:
AI/Spec-Driven Textbook Creation for "Teaching Physical AI & Humanoid Robotics"
using Docusaurus, GitHub Pages deployment, Spec-Kit Plus, and Claude Code.

Purpose:
Create a full university-level textbook that teaches students the foundations,
mechanics, algorithms, systems, and practical implementation of Physical AI and
Humanoid Robotics. The book must be accurate, structured, educational, and
suitable for academic use in a semester-long course.

Core principles:
- Accuracy verified against robotics research, academic papers, and primary sources
- Clarity suitable for university students (computer science, robotics, or engineering background)
- Progressive learning (basic → intermediate → advanced robotics concepts)
- Reproducibility of all examples, simulations, and code snippets
- Educational design: each chapter must teach, reinforce, and assess understanding
- Content aligned with Docusaurus best practices and textbook-style formatting
- Maintainability and modular structure for future course revisions

Key standards:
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

Target audience:
- Undergraduate or graduate students studying robotics, AI, mechanical engineering, or computer science
- Educators teaching robotics or AI courses
- Practitioners building humanoid robots or embedded systems

Constraints:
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

Success criteria:
- Textbook builds with zero Docusaurus errors
- GitHub Pages deployment passes without warnings or broken links
- All robotics concepts are technically correct and validated
- All mathematical formulas are correct and consistent
- All code examples run without modification
- Readability: Flesch-Kincaid grade 9–12 (academic but accessible)
- No factual contradictions across chapters
- Educational flow is coherent, progressive, and classroom-ready
- Zero plagiarism; all external sources properly referenced

## Response snapshot

The project constitution has been updated to version **0.2.0**. This is a minor version bump due to the significant additions of project definition, core principles, key standards, target audience, constraints, and success criteria.

**Manual Follow-up Required**:
*   Please update the `RATIFICATION_DATE` in `.specify/memory/constitution.md` with the original adoption date.
*   The command file `.specify/templates/commands/sp.constitution.md` was not found during the consistency check. You may need to create or update it.

**Suggested commit message**:
`docs: amend constitution to v0.2.0 (project definition, principles, standards, and constraints)`

## Outcome

- ✅ Impact: Project constitution updated.
- 🧪 Tests: None
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: user query
- 🧠 Reflection: Successfully updated the constitution and created a PHR.

## Evaluation notes (flywheel)

- Failure modes observed: Bash command for PHR creation failed multiple times; resolved by direct Write tool use.
- Graders run and results (PASS/FAIL): None
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): Investigate Bash environment to understand subshell/variable assignment issues.
