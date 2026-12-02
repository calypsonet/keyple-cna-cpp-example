# *****************************************************************************
# Copyright (c) 2026 Calypso Networks Association https://calypsonet.org/     *
#                                                                             *
# See the NOTICE file(s) distributed with this work for additional            *
# information regarding copyright ownership.                                  *
#                                                                             *
# This program and the accompanying materials are made available under the    *
# terms of the Eclipse Distribution License 1.0 which is available at         *
# https://www.eclipse.org/org/documents/edl-v10.php                           *
#                                                                             *
# SPDX-License-Identifier: BSD-3-Clause                                       *
# *****************************************************************************/

CMAKE_MINIMUM_REQUIRED(VERSION 3.5)

PROJECT(KeypleCnaCppExample C CXX)

SET(CMAKE_MACOSX_RPATH 1)
SET(CMAKE_CXX_STANDARD 11)
SET(CMAKE_CXX_STANDARD_REQUIRED ON)

# Compilers
SET(CMAKE_C_COMPILER_WORKS 1)
SET(CMAKE_CXX_COMPILER_WORKS 1)

# Compiler warnings (compiler/OS selection itself is now handled by the
# Conan profile in use).
IF(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang|AppleClang")
    ADD_COMPILE_OPTIONS(-Wall -Wextra -Wdeprecated -Wno-overloaded-virtual -pedantic -pedantic-errors -Werror)
ELSEIF(MSVC)
    ADD_COMPILE_OPTIONS(/W4 /WX /EHsc)
ENDIF()

# Set common output directory
SET(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)
SET(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# Dependencies are supplied by Conan (requires) via CMakeDeps
FIND_PACKAGE(keyple-util-cpp-lib REQUIRED CONFIG)
FIND_PACKAGE(keypop-reader-cpp-api REQUIRED CONFIG)
FIND_PACKAGE(keypop-calypso-card-cpp-api REQUIRED CONFIG)
FIND_PACKAGE(keypop-storagecard-cpp-api REQUIRED CONFIG)
FIND_PACKAGE(keyple-service-cpp-lib REQUIRED CONFIG)
FIND_PACKAGE(keyple-card-calypso-cpp-lib REQUIRED CONFIG)
FIND_PACKAGE(keyple-plugin-pcsc-cpp-lib REQUIRED CONFIG)
FIND_PACKAGE(keyple-card-cna-storagecard-cpp-lib REQUIRED CONFIG)

# Add projects
ADD_SUBDIRECTORY(${CMAKE_CURRENT_SOURCE_DIR}/storagecard-pcsc)
