cmake_minimum_required(VERSION 3.15)
project(image_client)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find packages
find_package(PkgConfig REQUIRED)
pkg_check_modules(ZMQ REQUIRED libzmq)

add_executable(image_client image_client.cpp)

# Include current directory for zmq.hpp and ZMQ headers
target_include_directories(image_client PRIVATE 
    ${CMAKE_CURRENT_SOURCE_DIR}
    ${ZMQ_INCLUDE_DIRS}
)

# Link directories and libraries
target_link_libraries(image_client PRIVATE 
    ${ZMQ_LIBRARIES}
)
target_link_directories(image_client PRIVATE ${ZMQ_LIBRARY_DIRS})
