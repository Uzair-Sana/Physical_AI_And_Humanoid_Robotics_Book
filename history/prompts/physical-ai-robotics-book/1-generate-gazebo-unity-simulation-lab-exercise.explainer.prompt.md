---
id: 1
title: Generate Gazebo Unity Simulation Lab Exercise
stage: explainer
date: 2025-12-06
surface: agent
model: claude-opus-4-5-20251101
feature: physical-ai-robotics-book
branch: 1-physical-ai-robotics-book
user: user
command: Generate a lab exercise for 'Simulate Humanoid Robots with Gazebo & Unity' that guides students through integrating a basic robot in both Gazebo and Unity with ROS 2. The lab should include:
labels: ["simulation", "gazebo", "unity", "ros2", "lab-exercise"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- F:/UZAIR DOCUMENTS/Spec-Driven Hackathon/Physical_AI_And_Humanoid_Robotics_Book/physical-ai-robotics-book/docs/lab-exercises/gazebo-unity-simulation.mdx
tests:
- None
---

## Prompt

Generate a lab exercise for 'Simulate Humanoid Robots with Gazebo & Unity' that guides students through integrating a basic robot in both Gazebo and Unity with ROS 2. The lab should include:

1.  **Introduction**: Briefly explain the lab's purpose and learning objectives (to simulate and control robots in Gazebo and Unity using ROS 2).
2.  **Prerequisites**: Python 3.8+, ROS 2 Humble/Iron, Gazebo installed, Unity 2022.3 LTS+ with ROS-TCP-Endpoint and Unity Robotics Hub.
3.  **Setup for Gazebo Integration**:
    *   Instructions to launch a simple Gazebo world with a basic differential drive robot (e.g., TurtleBot3-like model, or a generic differential robot from `ros_gz_sim_demos`).
    *   Instructions to run the `gazebo_ros2_interface.py` node (from `docs/code/ros2/`).
    *   Instructions to control the robot using `ros2 topic pub /cmd_vel`.
    *   Instructions to visualize laser scan data using `ros2 topic echo /scan` and `rviz2`.
4.  **Setup for Unity Integration**:
    *   Instructions to create a new Unity project, import Unity Robotics Hub, and `ROS-TCP-Endpoint`.
    *   Instructions to import a simple humanoid robot model (e.g., from Unity's examples or a basic URDF import).
    *   Instructions to attach the `RosUnityInterface.cs` script (from `docs/code/unity/`) to the robot GameObject.
    *   Instructions to configure the virtual camera and set up the `ROS-TCP-Endpoint` connection.
    *   Instructions to run the `unity_robot_controller.py` node (from `docs/code/ros2/`).
    *   Instructions to observe the robot's movement in Unity based on ROS 2 commands and camera image publishing.
5.  **Reflection Questions**: Ask questions to compare the simulation experiences in Gazebo and Unity.
6.  **Further Exploration**: Suggest ideas for extending the lab (e.g., adding more complex sensors, implementing basic navigation in both simulators).

Structure the output as a complete MDX file, ready to be written to `physical-ai-robotics-book/docs/lab-exercises/gazebo-unity-simulation.mdx`. Ensure all code snippets are properly formatted in Markdown code blocks and any bash commands are clearly indicated.

## Response snapshot

The lab exercise document 'Simulate Humanoid Robots with Gazebo & Unity' was successfully generated and written to `F:/UZAIR DOCUMENTS/Spec-Driven Hackathon/Physical_AI_And_Humanoid_Robotics_Book/physical-ai-robotics-book/docs/lab-exercises/gazebo-unity-simulation.mdx`.

## Outcome

- ✅ Impact: Lab exercise created successfully.
- 🧪 Tests: N/A
- 📁 Files: One new MDX lab exercise file created.
- 🔁 Next prompts: None
- 🧠 Reflection: The lab exercise covers all requested sections and provides clear instructions for setting up Gazebo and Unity simulations with ROS 2.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
