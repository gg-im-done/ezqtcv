cmake_minimum_required(VERSION 3.31)

project(
    ezqtcv
    VERSION 1.0
    HOMEPAGE_URL "https://com.com"
    LANGUAGES CXX
)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(Qt6 REQUIRED COMPONENTS Widgets)
find_package(OpenCV REQUIRED)

add_executable(${PROJECT_NAME}
    src/main.cpp
    src/info.cpp
)

target_link_libraries(${PROJECT_NAME}
    PRIVATE
        Qt6::Widgets
        ${OpenCV_LIBS}
)

install(
    TARGETS ${PROJECT_NAME}
    RUNTIME DESTINATION bin
)
