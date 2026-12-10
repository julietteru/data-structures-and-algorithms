cmake_minimum_required(VERSION 3.20)

project(alg_dst_cpp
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
file(GLOB_RECURSE ALG_DST_SOURCES CONFIGURE_DEPENDS
    "${CMAKE_CURRENT_SOURCE_DIR}/algorithms/*.cpp"
    "${CMAKE_CURRENT_SOURCE_DIR}/data-structures/*.cpp"
    "${CMAKE_CURRENT_SOURCE_DIR}/patterns/*.cpp"
    "${CMAKE_CURRENT_SOURCE_DIR}/problems/*.cpp"
)

# Create the alg_dst library
add_library(alg_dst STATIC ${ALG_DST_SOURCES})

# Make project headers accessible
target_include_directories(alg_dst
    PUBLIC
        ${CMAKE_CURRENT_SOURCE_DIR}
)


# Discover test source files
file(GLOB_RECURSE ALG_DST_TEST_SOURCES CONFIGURE_DEPENDS
    "${CMAKE_CURRENT_SOURCE_DIR}/tests/*-tests.cpp"
)

# Create the test executable
add_executable(alg_dst_tests ${ALG_DST_TEST_SOURCES})

# Link alg_dst and GoogleTest
target_link_libraries(alg_dst_tests
    PRIVATE
        alg_dst
        GTest::gtest_main
)

# Discover and register GoogleTest cases with CTest
include(GoogleTest)
gtest_discover_tests(alg_dst_tests)

