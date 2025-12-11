# 007-lab-setups

## Decision
The core curriculum will maintain a **simulation focus**, with **optional mentions of various physical robot platforms** for advanced students/educators.

## Context
The textbook covers humanoid robotics, and a decision is needed on the extent to which physical robots (proxy humanoid, miniature, premium full humanoid) will be integrated into the labs and examples. The capstone is simulation-only (`CI-001`), and the specification emphasizes reproducibility in simulations. The "Hardware & Simulation Requirements" section lists optional robot lab setups.

## Alternatives
-   **Mandatory physical robot labs**: Require students to use specific physical robots for certain exercises.
-   **Exclusive simulation**: No mention or discussion of physical robots.

## Rationale
The simulation-focused approach with optional physical robot mentions was chosen because it:
-   **Aligns with capstone scope**: Directly supports the simulation-only capstone decision (`CI-001`), ensuring consistency throughout the textbook.
-   **Emphasizes reproducibility**: Removes the dependency on specific, potentially expensive, or hard-to-access physical hardware, making the core curriculum reproducible for a wider audience.
-   **Provides exposure to diversity**: Optional mentions of various robot platforms (e.g., Unitree Go2 Edu, Hiwonder TonyPi Pro/Robotis OP3, Unitree G1) offer students theoretical exposure to different physical systems without mandating their purchase.

## Consequences
-   **Positive Impacts**: Broad accessibility, high reproducibility of core labs, theoretical exposure to diverse physical robots.
-   **Negative Impacts**: Less direct hands-on experience with physical hardware in the core curriculum, which might be a drawback for students seeking immediate practical robot interaction.
-   **Mitigation**: Detailed simulation examples will provide a rich virtual hands-on experience. Optional sections will provide resources and guidance for those who wish to experiment with physical robots.
