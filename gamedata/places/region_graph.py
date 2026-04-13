from .places import REGION

class REGION_GRAPH:
    graph = {
        REGION.SINKING_COUNTRY: {
            REGION.CAPE_NORTH: 3,
            REGION.DRIFTWOOD_ISLETS: 3.4,
            REGION.FEN_BOG: 3,
            REGION.SMUGGLER_COVES: 4.6
        },
        REGION.FEN_BOG: {
            REGION.SINKING_COUNTRY: 3,
            REGION.NEW_ARGYLL: 2.4,
            REGION.INFINITY: 2.8
        },
        REGION.CAPE_NORTH: {
            REGION.SINKING_COUNTRY: 3,
            REGION.DRIFTWOOD_ISLETS: 1.2
        },
        REGION.DRIFTWOOD_ISLETS: {
            REGION.SINKING_COUNTRY: 3.4,
            REGION.CAPE_NORTH: 1.2,
            REGION.SECTOR_01: 8.9,
            REGION.SECTOR_02: 9.3
        },
        REGION.SECTOR_01: {
            REGION.DRIFTWOOD_ISLETS: 8.9,
            REGION.SECTOR_02: 1.4,
            REGION.SECTOR_03: 2.4
        },
        REGION.SECTOR_02: {
            REGION.DRIFTWOOD_ISLETS: 9.3,
            REGION.SECTOR_01: 1.4,
            REGION.SECTOR_03: 0.8
        },
        REGION.SECTOR_03: {
            REGION.SECTOR_02: 0.8,
            REGION.SECTOR_01: 2.4
        },
        REGION.SMUGGLER_COVES: {
            REGION.SINKING_COUNTRY: 4.6,
            REGION.MOUNT_HODGSON: 3.2,
            REGION.WILD_COAST: 3.2
        },
        REGION.WILD_COAST: {
            REGION.SMUGGLER_COVES: 3.2,
            REGION.MOUNT_HODGSON: 2.4,
            REGION.WHALERS_BAY: 6.8
        },
        REGION.MOUNT_HODGSON: {
            REGION.SMUGGLER_COVES: 3.2,
            REGION.WILD_COAST: 2.4,
            REGION.NEW_ARGYLL: 1.4
        },
        REGION.NEW_ARGYLL: {
            REGION.FEN_BOG: 2.4,
            REGION.MOUNT_HODGSON: 1.4,
            REGION.SILENT_MOUNTAIN: 1.3,
            REGION.INFINITY: 2.7,
            REGION.LAKE_COUNTRY: 3.3
        },
        REGION.INFINITY: {
            REGION.FEN_BOG: 2.8,
            REGION.NEW_ARGYLL: 2.7
        }
    }