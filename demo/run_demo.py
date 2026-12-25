"""
Runs src/warehouse_system.py without a Q-Arm.

The real program expects two things from the robot environment: `arm` and
`scan_barcode()`. This script supplies stand-ins that print each arm command
and read the order from the keyboard, then runs the program unchanged.

    python demo/run_demo.py            interactive
    python demo/run_demo.py --auto     plays a sample order by itself

This shows the software flow only. It does not simulate gripping or physics.
"""
import argparse
import builtins
import os
import random
import runpy
import shutil
import tempfile
import time
from pathlib import Path

DEMO = Path(__file__).resolve().parent
PROGRAM = DEMO.parent / "src" / "warehouse_system.py"

# Answers used by --auto, in the order the program asks for them
AUTO_ANSWERS = [
    "demo_user",             # UserID (not registered yet)
    "",                      # "User not found" prompt
    "demo_user",             # sign up: username
    "weak",                  # sign up: rejected password
    "Robot.Arm1",            # sign up: accepted password
    "demo_user",             # log in
    "Robot.Arm1",
    "Sponge Rook Laptop",    # first order, with one unknown product
    "N",                     # keep ordering
    "Bowl Sponge",           # second order
    "Y",                     # finished
]


class SimulatedArm:
    """Prints the Q-Arm commands used by the program instead of moving a robot."""

    def home(self):
        print("  [arm] home")

    def rotate_base(self, degrees):
        print(f"  [arm] rotate base {degrees:+} deg")

    def rotate_shoulder(self, degrees):
        print(f"  [arm] rotate shoulder {degrees:+} deg")

    def rotate_gripper(self, degrees):
        # In the program, positive angles open the gripper and negative close it
        print(f"  [arm] {'open' if degrees > 0 else 'close'} gripper ({degrees:+} deg)")

    def set_arm_position(self, position):
        x, y, z = position
        print(f"  [arm] move to x={x:.3f}  y={y:.3f}  z={z:.3f}")


def scan_barcode():
    return input("Scan products (names separated by spaces): ")


def main():
    parser = argparse.ArgumentParser(description="Run the order system without a Q-Arm.")
    parser.add_argument("--auto", action="store_true", help="play a sample order")
    args = parser.parse_args()

    if args.auto:
        random.seed(1)  # same discount every time
        answers = iter(AUTO_ANSWERS)

        def scripted_input(prompt=""):
            answer = next(answers)
            print(f"{prompt}{answer}")
            return answer

        builtins.input = scripted_input

    time.sleep = lambda seconds: None  # no robot to wait for

    # Work in a temporary folder so accounts and orders are not left behind
    start = Path.cwd()
    with tempfile.TemporaryDirectory() as folder:
        shutil.copy(DEMO / "products.csv", folder)
        os.chdir(folder)
        try:
            runpy.run_path(
                str(PROGRAM),
                init_globals={"arm": SimulatedArm(), "scan_barcode": scan_barcode},
                run_name="__main__",
            )
        finally:
            os.chdir(start)


if __name__ == "__main__":
    main()
