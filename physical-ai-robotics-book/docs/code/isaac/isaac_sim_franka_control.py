import carb
from omni.isaac.kit import SimulationApp

# This assumes that the 'omni.isaac.robot_description' extension is installed and enabled
# If you encounter issues, ensure you have the necessary Isaac Sim packages installed.

# Start Isaac Sim programmatically
CONFIG = {"headless": True}  # Set to False to run with UI
simulation_app = SimulationApp(CONFIG)

import numpy as np
import omni
from omni.isaac.core import World
from omni.isaac.core.articulations import Articulation
from omni.isaac.core.utils.nucleus import get_assets_root_path
from omni.isaac.core.utils.stage import add_reference_to_stage
from omni.isaac.franka.controllers import RMPFlowController
from omni.isaac.franka.tasks import PickPlace
import time

class FrankaControlApp:
    def __init__(self):
        self.world = World(stage_units_in_meters=1.0)
        self.franka = None

    async def setup_scene(self):
        self.world.scene.add_default_ground_plane()

        assets_root_path = get_assets_root_path()
        if assets_root_path is None:
            carb.log_error("Could not find Isaac Sim assets folder, exiting.")
            simulation_app.close()
            return

        # Load Franka Emika Panda robot
        robot_asset_path = assets_root_path + "/Isaac/Robots/Franka/franka_alt_fingers.usd"
        add_reference_to_stage(usd_path=robot_asset_path, prim_path="/World/Franka")
        self.franka = self.world.scene.add(
            Articulation(prim_path="/World/Franka", name="franka_robot", translation=np.array([0.0, 0.0, 0.0]))
        )

        # Wait for Isaac Sim to load the robot
        self.world.scene.enable_all_usd_physics()
        await self.world.reset_async()

        if self.franka:
            self.franka.initialize()
            carb.log_info("Franka robot loaded and initialized.")
            print(f"Franka joint names: {self.franka.get_joint_names()}")
        else:
            carb.log_error("Franka robot not found after loading.")
            simulation_app.close()
            return

    async def run_simulation(self):
        await self.setup_scene()

        if not self.franka:
            return

        # Get the number of joints for Franka (7 arm joints + 2 gripper joints)
        num_franka_joints = len(self.franka.get_joints_indices())
        if num_franka_joints < 9: # Expect at least 7 arm joints and 2 gripper
            carb.log_error(f"Unexpected number of Franka joints: {num_franka_joints}")
            simulation_app.close()
            return

        # Define a target joint configuration (example values for 7 arm joints)
        # These are just example values, adjust as needed.
        # Ensure the number of values matches the number of controllable joints (usually 7 for the arm)
        # Gripper joints are usually controlled separately or implicitly.
        target_joint_angles = np.array([0.0, -0.785, 0.0, -2.356, 0.0, 1.571, 0.785, 0.04, 0.04]) # Last two are gripper
        # Clamp gripper values to be within limits (0.0 to 0.04)
        target_joint_angles[-2:] = np.clip(target_joint_angles[-2:], 0.0, 0.04)


        carb.log_info(f"Setting target joint angles: {target_joint_angles}")

        # Apply joint position control
        # The 'omni.isaac.franka' extension includes joint controllers
        # For direct joint control, we can set target positions.
        self.franka.set_joint_position_targets(target_joint_angles)


        for i in range(500): # Run for some steps to see the robot move
            self.world.step(render=True)
            if i % 50 == 0:
                current_joint_positions = self.franka.get_joint_positions()
                # print(f"Step {i}, Current joint positions: {current_joint_positions}")
            # Check if the robot has reached the target
            # if np.allclose(current_joint_positions[:7], target_joint_angles[:7], atol=0.01):
            #     carb.log_info(f"Robot reached target configuration at step {i}.")
            #     break

        carb.log_info("Simulation finished.")
        simulation_app.close()

if __name__ == "__main__":
    app = FrankaControlApp()
    simulation_app.update_event_loop()
    simulation_app.new_stage_async().wait()
    simulation_app.run_until_closed()

    # The run_simulation needs to be called after the stage is ready
    app.run_simulation()
    # The application will close once run_simulation completes.
