cmake_minimum_required(VERSION 3.8)
project(cashew_robot_navigation)

find_package(ament_cmake REQUIRED)

install(DIRECTORY
  launch
  config
  rviz
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS
  scripts/multi_goal_test.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
