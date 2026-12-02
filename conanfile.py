#******************************************************************************
#* Copyright (c) 2026 Calypso Networks Association https://calypsonet.org/    *
#*                                                                            *
#* See the NOTICE file(s) distributed with this work for additional           *
#* information regarding copyright ownership.                                 *
#*                                                                            *
#* This program and the accompanying materials are made available under the   *
#* terms of the Eclipse Distribution License 1.0 which is available at        *
#* https://www.eclipse.org/org/documents/edl-v10.php                          *
#*                                                                            *
#* SPDX-License-Identifier: BSD-3-Clause                                      *
#******************************************************************************/

from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout


class KeypleCnaCppExampleConan(ConanFile):
    # Plain application: built with `conan build`, never packaged.
    settings = "os", "arch", "compiler", "build_type"
    generators = "CMakeDeps", "CMakeToolchain"

    options = {
        "with_tests": [True, False]
    }

    default_options = {
        "with_tests": False
    }

    def requirements(self):
        self.requires("keyple-util-cpp-lib/[~2.4.1]")
        self.requires("keypop-reader-cpp-api/[~2.1.0]")
        self.requires("keypop-calypso-card-cpp-api/[~2.2.0]")
        self.requires("keypop-storagecard-cpp-api/[~1.2.0]")
        self.requires("keyple-service-cpp-lib/[~3.4.1]")
        self.requires("keyple-card-calypso-cpp-lib/[~3.2.2]")
        self.requires("keyple-plugin-pcsc-cpp-lib/[~2.6.3]")
        self.requires("keyple-card-cna-storagecard-cpp-lib/[~2.3.1]")

    def layout(self):
        cmake_layout(self)

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
