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


## IL2CPP declaration results (2026-12-27)

The ARM64 IL2CPP dump completed successfully in GitHub Actions run [52107109301](https://github.com/afifcaranks-rgb/Stick-war-modifikasi-test/actions/runs/52107109301). The uploaded artifact contains a 17.9 MB `dump.cs` and the method-name extraction report.

The following declarations are confirmed by the generated metadata dump:

| Declaring type | Method declaration | RVA |
|---|---|---:|
| `StickWar.Game.AssetCache` | `public static GameObject GetUnitPrefab(Unit.Type unitType)` | `0x168DE0C` |
| `StickWar.Game.Level` | `protected virtual Unit SpawnUnit(Team team, Unit.Type type)` | `0x158A61C` |
| `StickWar.Game.Level` | `public Unit RiserSpawn(Team team, bool insideFriendlyArmy = true, Unit unitToSpawnAround)` | `0x158A284` |
| `StickWar.Game.Team` | `public Unit BuildUnit(Unit.Type unitType, bool includePopulation = false, Level.SpawnGroup group, Level.UnitOverrides unitOverridesFromSpawnGroup)` | `0x15A5D50` |
| `StickWar.Game.Unit` | `public void SetAsReinforcement()` | `0x15C8250` |
| `StickWar.Game.Levels.EndlessDeads` | `private Unit BuildUnit(Unit.Type type)` | `0x1583130` |
| `StickWar.Game.Levels.EndlessDeads` | `protected override Unit SpawnUnit(Team team, Unit.Type type)` | `0x1583D5C` |

The `Level` type also exposes `friendlyTeam`, `enemyTeam`, `friendlyAi`, and `enemyAi`; the `Team` type owns a unit list, build queue, population counters, and a `BuildUnit` method. This supports the conclusion that spawning is expected to pass through a team-aware game path rather than simply instantiate a prefab GameObject.

### Confidence and limits

- **Confirmed:** method owners, declarations, and RVAs above exist in the ARM64 dump.
- **Strong inference:** `Team.BuildUnit` is a central team-aware creation entry point, while `Level.SpawnUnit` is a virtual level-specific hook.
- **Not confirmed:** method bodies, exact call order, whether the game enforces build cost/population in these methods, and the correct parameters for each mode. Il2CppDumper's generated `dump.cs` contains declarations, not decompiled method bodies.
- **Not implemented:** no runtime hook, injected overlay, or APK modification has been built or tested.

### Next investigation

Inspect native ARM64 code around the confirmed RVAs and correlate calls to `Team.BuildUnit`, `Level.SpawnUnit`, `AssetCache.GetUnitPrefab`, and `Unit.SetAsReinforcement`. Only after the team and initialization path is understood should an offline-only spawn UI be wired to it. Avoid direct prefab instantiation because it can omit required team, formation, population, and unit-registration state.
