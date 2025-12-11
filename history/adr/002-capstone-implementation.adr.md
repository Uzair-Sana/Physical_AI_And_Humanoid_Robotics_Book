# 002-capstone-implementation

## Decision
The capstone project will be **simulation-only**, with **optional Jetson hardware integration** for advanced students.

## Context
The textbook aims to provide a comprehensive learning experience, including a capstone project. A critical decision involves balancing accessibility for all students with the desire to offer practical, hardware-based experience. The specification emphasizes reproducibility and suitability for students to perform experiments.

## Alternatives
-   **Strictly simulation-only**: No mention or support for physical hardware.
-   **Mandatory Jetson hardware integration**: Require all students to use Jetson hardware for the capstone.

## Rationale
This hybrid approach was chosen because it:
-   **Ensures accessibility**: Students without access to expensive Jetson hardware can still complete the core capstone project, aligning with reproducibility goals (FR-017).
-   **Provides a clear baseline**: The simulation-only approach serves as the primary, guaranteed learning path.
-   **Offers advanced engagement**: Optional Jetson integration caters to advanced students or educators with hardware, allowing deeper practical exploration without making it a barrier for the majority.

## Consequences
-   **Positive Impacts**: Broad accessibility, clear core curriculum, flexibility for advanced learners.
-   **Negative Impacts**: Optional hardware might not be fully integrated into the core learning path for all students, potentially creating a disparity in practical experience. This requires clear labeling and separation of advanced content to avoid confusion.
-   **Mitigation**: Detailed simulation examples will be provided, and optional hardware instructions will be clearly marked as such, with necessary setup guides.
