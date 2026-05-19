cmake_minimum_required(VERSION 3.20)

project(c_temel_ogrenme C)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

file(GLOB_RECURSE SOLUTION_FILES CONFIGURE_DEPENDS
    "${CMAKE_SOURCE_DIR}/temel/*.c"
    "${CMAKE_SOURCE_DIR}/orta/*.c"
    "${CMAKE_SOURCE_DIR}/zor/*.c"
)

foreach(SOURCE_FILE ${SOLUTION_FILES})
    get_filename_component(SOURCE_NAME "${SOURCE_FILE}" NAME_WE)
    set(TARGET_NAME "c_${SOURCE_NAME}")
    add_executable("${TARGET_NAME}" "${SOURCE_FILE}")
endforeach()
