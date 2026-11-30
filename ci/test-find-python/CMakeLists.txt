cmake_minimum_required(VERSION 3.20)

project(TestFindPython LANGUAGES NONE)

find_package(Python3 COMPONENTS Interpreter Development REQUIRED)

message(STATUS "Python3_EXECUTABLE: ${Python3_EXECUTABLE}")
message(STATUS "Python3_VERSION:     ${Python3_VERSION}")
message(STATUS "Python3_INCLUDE_DIRS: ${Python3_INCLUDE_DIRS}")
message(STATUS "Python3_LIBRARIES:    ${Python3_LIBRARIES}")
