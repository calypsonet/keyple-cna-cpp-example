# *****************************************************************************
# Copyright (c) 2026 Calypso Networks Association https://calypsonet.org/     *
#                                                                             *
# Access, distribution and usage restricted to effective members of the      *
# Calypso Networks Association.                                              *
#                                                                             *
# This program and the accompanying materials are made available under the   *
# terms of the CNAML - (Calypso Networks Association Member License).        *
#                                                                             *
# SPDX-License-Identifier: LicenseRef-CNAML                                   *
# *****************************************************************************/

SET(EXECUTABLE_NAME Main_MultiTech_ScheduledSelection_Pcsc)

INCLUDE_DIRECTORIES(

    ${CMAKE_CURRENT_SOURCE_DIR}/src/main
)

ADD_EXECUTABLE(

    ${EXECUTABLE_NAME}

    ${CMAKE_CURRENT_SOURCE_DIR}/src/main/CardReaderObserver.cpp
    ${CMAKE_CURRENT_SOURCE_DIR}/src/main/Main_MultiTech_ScheduledSelection_Pcsc.cpp
)

TARGET_LINK_LIBRARIES(

    ${EXECUTABLE_NAME}

    Keyple::Util
    Keypop::Reader
    Keypop::Calypso::Card
    Keypop::StorageCard
    Keyple::Service
    Keyple::Card::Calypso
    Keyple::Plugin::Pcsc
    Keyple::Card::Cna::StorageCard
)
