# 006-simulation-infrastructure

## Decision
The primary target for simulation reproducibility will be a **local high-performance workstation** (RTX 4070 Ti+ GPU, 64GB RAM, Intel i7/AMD Ryzen 9, Ubuntu 22.04), with acknowledgement of cloud alternatives for users lacking local resources.

## Context
The textbook includes extensive simulation exercises using Gazebo, Unity, and NVIDIA Isaac Sim. Ensuring these simulations are reproducible for students is critical (FR-017). A decision is needed regarding the assumed computing environment. The hardware requirements section in the spec outlines a "Digital Twin Workstation."

## Alternatives
-   **Exclusively cloud-based simulation**: Rely entirely on cloud-based platforms for all simulations (e.g., Ether lab, NVIDIA Omniverse Cloud).
-   **Flexible local hardware**: Provide guidance for a wide range of local hardware, without a specific baseline.

## Rationale
The local high-performance workstation approach was chosen because it:
-   **Provides direct control**: Students have full control over their simulation environment, which is beneficial for learning and debugging complex robotics setups.
-   **Avoids cloud costs/complexities**: Eliminates the need for students to manage cloud subscriptions, billing, and potential network latency issues that can complicate simulation.
-   **Establishes a clear baseline**: The specified hardware provides a known, performant environment against which all examples and labs will be developed and tested, maximizing reproducibility for the target audience.
-   **Aligned with existing spec**: The spec already details these workstation requirements.

## Consequences
-   **Positive Impacts**: High reproducibility on target hardware, lower barrier to entry (no recurring cloud costs), better performance for complex simulations.
-   **Negative Impacts**: Limits accessibility for students who do not possess a high-end local workstation.
-   **Mitigation**: The textbook will clearly state minimum specifications, discuss potential limitations for lower-end hardware, and include brief guidance on exploring cloud alternatives for those who cannot meet the local requirements.
