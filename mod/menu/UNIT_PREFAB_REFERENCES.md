# Confirmed unit prefab references

Extracted from the original game's `units_assets_all_82db53f2705c56fc9d19d98f6515a6d0.bundle` using UnityPy. These are GameObject asset path IDs, not proof of a working runtime spawn call.

| Menu entry | Prefab | Unity path ID |
|---|---|---:|
| Swordwrath | Swordwrath | `-7877520781813254893` |
| Archidon (Archer prefab) | Archer | `3067757607327172503` |
| Spearton | Spearton | `8255149679617897298` |
| Magikill | Magikill | `1216740033093799366` |
| Giant | Giant | `-7886768295992704319` |
| Miner | Miner | `-3565111070119637208` |
| Boss Giant prototype | Giant + `upgrades/FinalGiantSkull` attachment | Giant path ID above |

## Important limitation

The prefab references are confirmed, but the game's actual battle controller/spawn API and team/ownership initialization have not yet been identified. Instantiating a prefab by itself may create an inert visual object rather than a functioning unit. The mod menu overlay and APK patch are therefore still pending. This report deliberately does not label the spawn feature as implemented.
