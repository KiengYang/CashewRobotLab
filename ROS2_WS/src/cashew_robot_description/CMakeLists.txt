cmake_minimum_required(VERSION 3.8)
project(cashew_robot_description)

find_package(ament_cmake REQUIRED)

install(DIRECTORY
  urdf
  config
  rviz
  meshes
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
