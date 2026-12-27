# Stick War: Legacy Mod Project

This repository is the workspace for an original-character mod experiment.

## Base package
- Original package is stored in the GitHub Release named **Apps** (tag: `Stickwar`).
- The release asset is an APKM bundle, not a single universal APK.
- Keep the original release asset unchanged as the backup.

## Workflow
1. Inspect the APKM bundle and identify its base APK and split APKs.
2. Inspect the Unity version and asset layout.
3. Create original character art and animation assets.
4. Determine whether the game supports adding a unit through data/assets or requires code changes.
5. Test changes on a separate copy and document compatibility.

## Important
A new playable unit may require more than a texture: model, animations, unit data, UI entry, and game logic may all be involved. Do not assume a texture replacement creates a new unit.

## Project folders
- `mod/characters/`: original character concepts and asset notes.
- `tools/`: documentation for inspection/build tools.
- `output/`: release-ready mod builds (do not commit generated files here unless intentionally publishing them).
