cmake_minimum_required(VERSION 3.16)
project(Multi_Language C CXX)

set(CJSON_SRC_DIR "${CMAKE_SOURCE_DIR}/cjson-ccpp-golden")
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

add_library(cjson SHARED
  "${CJSON_SRC_DIR}/cJSON.c"
)
target_include_directories(cjson PUBLIC "${CJSON_SRC_DIR}")
target_compile_definitions(cjson PRIVATE CJSON_EXPORT_SYMBOLS)
set_target_properties(cjson PROPERTIES
  OUTPUT_NAME "cjson"
  RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
  LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
  ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
)

add_library(multilang_cjson_cpp SHARED
  integration/cpp/cjson_cpp_bridge.cpp
)
target_include_directories(multilang_cjson_cpp
  PUBLIC
    "${CMAKE_SOURCE_DIR}/integration/cpp"
    "${CJSON_SRC_DIR}"
)
target_link_libraries(multilang_cjson_cpp PRIVATE cjson)
set_target_properties(multilang_cjson_cpp PROPERTIES
  OUTPUT_NAME "multilang_cjson_cpp"
  RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
  LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
  ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
)

# Upstream cJSON tests remain under cjson-ccpp-golden/ and can be built with:
#   cmake -S cjson-ccpp-golden -B cmake-out/cjson-upstream && cmake --build cmake-out/cjson-upstream