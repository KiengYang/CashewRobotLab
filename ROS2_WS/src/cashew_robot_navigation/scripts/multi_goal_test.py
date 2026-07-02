#!/usr/bin/env python3
"""Send a batch of NavigateToPose goals in sequence and log outcomes.

Replaces one-off manual `ros2 action send_goal` calls with a repeatable
trial harness: for each (x, y) in GOALS, sends a NavigateToPose goal from
wherever the robot currently is, waits for the result, and records
success/failure, error_code, recovery count, and elapsed time. Prints a
summary table at the end.

Run with the full stack already up (gazebo + slam + navigation):
    python3 multi_goal_test.py
"""
import sys
import time

import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from nav2_msgs.action import NavigateToPose
from nav2_msgs.srv import ClearEntireCostmap
from geometry_msgs.msg import PoseStamped

# Goal points in map frame. Assumes slam.launch.py was started with the
# robot at world origin, so map frame ~= world frame ~= the tree
# coordinates in orchard_placeholder.sdf.
#
# All >=1.27m clearance from every tree (verified against the 13 tree
# positions in orchard_placeholder.sdf) -- deliberately NOT testing tight
# maneuvering near obstacles here. An earlier batch with closer goals
# found the robot can get wedged near-permanently against a real tree
# during a failed recovery (stuck at the same position for 5 straight
# trial failures) -- that's a distinct, more serious problem than general
# reliability and is tracked separately (see SLAM and Navigation.md).
# This list measures baseline reliability without triggering it.
GOALS = [
    (1.0, 0.5),
    (0.5, -1.5),
    (2.0, 1.8),
    (0.0, 2.5),
    (1.5, -2.5),
    (0.8, -0.8),
]


class MultiGoalTester(Node):
    def __init__(self):
        super().__init__("multi_goal_tester")
        self._client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self._clear_local = self.create_client(
            ClearEntireCostmap, "/local_costmap/clear_entirely_local_costmap"
        )
        self._clear_global = self.create_client(
            ClearEntireCostmap, "/global_costmap/clear_entirely_global_costmap"
        )

    def clear_costmaps(self):
        """Stale marks accumulate in the local costmap across rapid
        back-to-back goal cycles (confirmed: cost histogram roughly halved
        after a manual clear mid-batch) -- clear both costmaps before each
        trial so failures don't cascade from leftover state.

        Must wait after clearing before planning: a cleared costmap is
        briefly unpopulated (no sensor data has re-marked it yet), and
        planning immediately afterward reproducibly hit "Start occupied"
        on the robot's own current cell -- worse than not clearing at all
        (confirmed: 0/6 with clear+immediate-goal vs 2/6 with no clearing).
        A short sleep gives at least one costmap update cycle to run first.
        """
        for client, name in ((self._clear_local, "local"), (self._clear_global, "global")):
            if not client.wait_for_service(timeout_sec=5.0):
                print(f"  (costmap clear service unavailable: {name})", flush=True)
                continue
            future = client.call_async(ClearEntireCostmap.Request())
            rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
        time.sleep(1.5)

    def send_goal(self, x, y):
        goal_msg = NavigateToPose.Goal()
        pose = PoseStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation.w = 1.0
        goal_msg.pose = pose

        if not self._client.wait_for_server(timeout_sec=10.0):
            return {"accepted": False, "error": "action server unavailable"}

        start = time.monotonic()
        send_future = self._client.send_goal_async(goal_msg)
        rclpy.spin_until_future_complete(self, send_future, timeout_sec=10.0)
        goal_handle = send_future.result()
        if goal_handle is None or not goal_handle.accepted:
            return {"accepted": False, "error": "goal rejected"}

        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future, timeout_sec=120.0)
        elapsed = time.monotonic() - start

        result_wrapper = result_future.result()
        if result_wrapper is None:
            return {"accepted": True, "error": "timed out waiting for result", "elapsed": elapsed}

        status = result_wrapper.status
        result = result_wrapper.result
        return {
            "accepted": True,
            "status": status,
            "error_code": getattr(result, "error_code", None),
            "elapsed": round(elapsed, 1),
        }


def main():
    rclpy.init()
    tester = MultiGoalTester()

    rows = []
    for i, (x, y) in enumerate(GOALS, 1):
        print(f"\n=== Trial {i}/{len(GOALS)}: goal ({x}, {y}) ===", flush=True)
        tester.clear_costmaps()
        outcome = tester.send_goal(x, y)
        print(outcome, flush=True)
        rows.append((i, x, y, outcome))

    print("\n=== Summary ===")
    succeeded = 0
    for i, x, y, outcome in rows:
        status = outcome.get("status")
        # GoalStatus.STATUS_SUCCEEDED == 4
        ok = status == 4
        succeeded += 1 if ok else 0
        print(
            f"Trial {i}: goal=({x},{y}) "
            f"{'SUCCEEDED' if ok else 'FAILED'} "
            f"status={status} error_code={outcome.get('error_code')} "
            f"elapsed={outcome.get('elapsed')}s"
        )
    print(f"\n{succeeded}/{len(GOALS)} trials succeeded")

    tester.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
