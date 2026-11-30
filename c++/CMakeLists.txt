cmake_minimum_required(VERSION 3.20)

project(alg-dst_cpp
    VERSION 1.0.0
    LANGUAGES CXX
)

# fetches dependencies
include(FetchContent)

FetchContent_Declare(
    googletest
    GIT_REPOSITORY https://github.com/google/googletest.git
    GIT_TAG v1.17.0
    GIT_SHALLOW TRUE
)

FetchContent_MakeAvailable(googletest)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
enable_testing()

# Collect implementation files
file(GLOB_RECURSE ALG-DST_SOURCES CONFIGURE_DEPENDS
    "${CMAKE_CURRENT_SOURCE_DIR}/algorithms/*.cpp"
    "${CMAKE_CURRENT_SOURCE_DIR}/datastructures/*.cpp"
    "${CMAKE_CURRENT_SOURCE_DIR}/patterns/*.cpp"
    "${CMAKE_CURRENT_SOURCE_DIR}/problems/*.cpp"
)

# Create the alg-dst library
add_library(alg-dst STATIC ${ALG-DST_SOURCES})

# Make project headers accessible
target_include_directories(alg-dst
    PUBLIC
        ${CMAKE_CURRENT_SOURCE_DIR}
)


# Discover test source files
file(GLOB_RECURSE ALG-DST_TEST_SOURCES CONFIGURE_DEPENDS
    "${CMAKE_CURRENT_SOURCE_DIR}/tests/*-tests.cpp"
)

# Create the test executable
add_executable(alg-dst_tests ${ALG-DST_TEST_SOURCES})

# Link alg-dst and GoogleTest
target_link_libraries(alg-dst_tests
    PRIVATE
        alg-dst
        GTest::gtest_main
)

# Discover and register GoogleTest cases with CTest
include(GoogleTest)
gtest_discover_tests(alg-dst_tests)

