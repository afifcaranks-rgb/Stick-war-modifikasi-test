# Boss Giant accessory-based character plan

## Agreed direction

Reuse the existing Stick War 2D Giant Spine rig and its original animation set. Do not build a new 3D character or replace the rig with a newly authored model.

The target is a distinct playable Boss Giant presentation made by changing or adding equipment/attachments while preserving the base character animation.

## Accessory leads to verify

- `upgrades/FinalGiantSkull` is the primary lead for the Boss head accessory.
- Giant helmet, armor, club, and other upgrade attachments are secondary leads.
- `Giant_Red` and `Giant_Red_Old` are enemy variants per the user's clarification; do not use them as the playable target by default.

## Required verification before integration

1. Map the Giant skeleton's slots and attachment names to the equipment Spine data.
2. Locate the exact `FinalGiantSkull` attachment and its atlas region.
3. Extract the corresponding texture/atlas and verify the appearance visually.
4. Identify the level 8 final-boss unit/configuration references.
5. Confirm how the game selects the Giant equipment skin and whether a separate unit entry can reference the same rig with Boss accessories.
6. Only then prepare a non-destructive mod build and test it.

## Current status

The existing scan confirms a Giant rig and an equipment candidate containing the `FinalGiantSkull` reference. It does not yet prove that the attachment is fully mapped to a texture or that a new playable unit has been registered. No APK has been modified or built.
