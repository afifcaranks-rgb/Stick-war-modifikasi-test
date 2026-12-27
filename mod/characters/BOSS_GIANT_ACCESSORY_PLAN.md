# Boss Giant accessory-based character plan

## Agreed direction

Reuse the existing Stick War 2D Giant Spine rig and original animations. Create a distinct playable Boss Giant presentation by selecting the existing boss skull accessory and other equipment attachments, not by making a new 3D model.

## Confirmed asset mapping

The latest scan artifact (GitHub Actions run 52068859433) confirms:

- The Giant character skeleton is Spine 4.1.24, 24 bones, 23 slots, with 18 animations.
- Its head/helmet slot is named `helm`.
- The Giant equipment Spine data in `sharedassets8.assets.split4` declares `upgrades/FinalGiantSkull` as an attachment on the root bone.
- The Giant skeleton JSON in `sharedassets3.assets.split4` contains a `helm` attachment entry named `upgrades/FinalGiantSkull`, positioned at x=-5.99, y=-20.65, scale 0.25, size 358x480.
- The equipment atlas metadata in the same Unity asset chunk lists `upgrades/FinalGiantSkull` with bounds 2,1566,358,480. This links the Boss skull name to a concrete atlas region.
- The same Giant rig includes additional equipment attachment names `upgrades/giant1`, `upgrades/giant2`, and `upgrades/giant3`.
- `Giant_Red` and `Giant_Red_Old` remain enemy variants per the user's clarification, not the target playable character.

## What this proves and what remains

The skull is not merely a text reference: it is present as an attachment in the Giant rig and as a named region in the equipment atlas metadata. This confirms we can reuse the original Giant model and equip its Boss skull without creating a new character rig.

The actual atlas PNG has not yet been extracted and visually checked. We also have not confirmed a safe way to register a second selectable unit that uses this same rig with the Boss equipment, rather than changing the regular Giant globally.

## Next steps

1. Extract the matching Giant equipment atlas PNG and verify the skull region visually.
2. Determine whether the Boss should also use the existing `giant1/giant2/giant3` attachments or keep the skull as the main distinctive accessory.
3. Trace the level 8 Boss unit/configuration and roster registration.
4. Build a non-destructive mod only after the asset and runtime references are mapped.

## Build status

No APK has been modified, signed, or built yet.