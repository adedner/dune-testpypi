cmake_minimum_required(VERSION 3.20)

project(TestFindPython LANGUAGES NONE)

find_package(Python3 COMPONENTS Interpreter Development REQUIRED)

message(STATUS "Python3_EXECUTABLE: ${Python3_EXECUTABLE}")
message(STATUS "Python3_VERSION:     ${Python3_VERSION}")
message(STATUS "Python3_INCLUDE_DIRS: ${Python3_INCLUDE_DIRS}")
message(STATUS "Python3_LIBRARIES:    ${Python3_LIBRARIES}")

message(STATUS "VIRTUAL_ENV = $ENV{VIRTUAL_ENV}")
message(STATUS "PATH        = $ENV{PATH}")
message(STATUS "Python3_FIND_VIRTUALENV = ${Python3_FIND_VIRTUALENV}")

execute_process(
  COMMAND python3 -c "import sys; print(sys.executable); print(sys.prefix); print(sys.base_prefix)"
  OUTPUT_VARIABLE PYTHON_INFO
  OUTPUT_STRIP_TRAILING_WHITESPACE
)
message(STATUS "python3 from CMake:\n${PYTHON_INFO}")
