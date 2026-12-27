# Spawn Runtime Investigation: Findings

## Verified unit component structure

The original `units_assets_all_82db53f2705c56fc9d19d98f6515a6d0.bundle` contains root GameObjects with a shared unit-controller MonoBehaviour, Rigidbody2D, PointEffector2D, and collider components.

The controller's serialized fields include:
- AI state and formation references
- attack ranges, damage, attack animations, and sounds
- build cost, build time, population
- health and max health
- selectable state
- skin and equipment slots
- `type`, `prefabType`, `isSpawnedAsReinforcement`, and `id`

This is strong evidence that these are unit prefab roots, not merely decorative sprites.

## Confirmed root objects

| Object | GameObject path ID | Unit component path ID | Script path ID | type / prefabType |
|---|---:|---:|---:|---:|
| Swordwrath | -7877520781813254893 | 40279614294488339 | 3017411668727427281 | 1 / 1 |
| Archer | 3067757607327172503 | 6274443496059570071 | -2291800543663981483 | 2 / 2 |
| Spearton | 8255149679617897298 | -9059547135646698670 | 8495139748113049734 | 3 / 3 |
| Magikill | 1216740033093799366 | -916281242053079610 | 6843396455448532333 | 4 / 4 |
| Giant | -7886768295992704319 | 3297558982340362945 | 2467794743817488069 | 5 / 5 |
| GiantBoss | -5609251960126353895 | -9191714022318649831 | 142564079789023230 | 9 / 9 |
| GiantLeader | 8667710302873556832 | 6837438933993953120 | 2467794743817488069 | 10 / 10 |
| Miner | -3565111070119637208 | 2462212855677308712 | 3926310290346822151 | 6 / 6 |

## GiantBoss serialized defaults

- Cost: 1500
- Build time: 20
- Population: 3
- Health / max health: 6000
- Selectable: true
- Skin: Giant
- Unit type and prefab type: 9
- Reinforcement flag: false
- Runtime instance ID in source prefab: -1

These are serialized prefab defaults, not a promise that the game will spawn the object through a menu.

## What remains unknown

The actual battle controller method that instantiates a unit and initializes its team, owner, AI, population, and economy has not yet been confirmed. A raw Unity prefab reference alone is insufficient. The IL2CPP metadata/runtime inspection workflow is now committed at `.github/workflows/inspect-spawn-runtime.yml` and is running to look for relevant method names.

## Current implementation status

- Unit prefab roots and controller components: verified.
- GiantBoss prefab candidate: verified.
- Runtime spawn method and initialization sequence: pending.
- In-game overlay: not implemented.
- Modified APK: not built.

## IL2CPP metadata leads

A first pass over the original `global-metadata.dat` found these relevant managed method/type-name strings:

- `BuildUnit`, `BuildUnit1` through `BuildUnit6`
- `BuildUnitsUpdate`
- `BuildUnitDelayed`
- `CreateUnit`
- `SpawnUnits`
- `RandomSpawnsCoroutine`
- `GetUnitPrefab` and `GetUnitPrefabForArmory`
- `SetAsReinforcement`
- `AddToFriendlySpawnGroupBasedOnCampaignUpgrades`
- `DeQueueUnit`

These are candidate names only. Raw metadata strings do not establish their declaring class, method signatures, call order, or whether they can be called safely from a mod overlay. A second GitHub Actions job is running Il2CppDumper to resolve method declarations and cross-references.
