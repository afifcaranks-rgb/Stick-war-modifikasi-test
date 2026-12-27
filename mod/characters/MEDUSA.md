# Medusa - Stick War 2 adaptation

Status: concept specification; not yet implemented in the game.

## Source concept
Medusa is the Chaos queen and final boss in Stick War 2. Her recognizable gameplay identity includes petrification and poisonous attacks. Some versions/descriptions also associate her with summoning Bombers. This project treats those abilities as inspiration and will tune them for Stick War: Legacy rather than copying game files.

## Legacy adaptation

- **Display name:** Medusa
- **Faction:** Chaos
- **Role:** Boss / elite magic unit
- **Visual direction:** Preserve the recognizable Medusa silhouette: a queen-like stick figure, snake-like hair, dark/gold royal accents, and a distinctive face/head silhouette. Keep the visual language simple enough to read at Legacy's camera scale.
- **Model base:** Use a compatible existing Legacy character rig as a structural starting point. Replace or add only the mesh/sprite parts needed for Medusa's silhouette.
- **Animation plan:** Reuse compatible idle, walk, hit, and defeat motions where possible. Create or adapt separate casting and petrification poses only if the existing animation set cannot express them.
- **Primary ability concept:** Petrifying gaze or spell effect. For balance, use a temporary stone status with a clear duration and visual feedback rather than an unbounded instant defeat.
- **Secondary ability concept:** Poison spit or a poison-ground effect, adapted to Legacy's existing effect system if one is available.
- **Optional summon:** Bomber summon is a later feature, not part of the first prototype.

## Prototype milestones

1. Inspect the release APKM and identify its split APKs, engine, and character asset format.
2. Locate the closest compatible Legacy character rig and document its skeleton/animation structure.
3. Create an original Medusa model/texture adaptation using the compatible rig.
4. Add placeholder animation/effect references and validate loading before implementing abilities.
5. Test in a separate copy of the game and record compatibility issues.

## Balance placeholders

Do not treat these as final game values. Set health, cost, cooldown, petrification duration, and poison strength only after the Legacy unit system is understood and tested.

## Asset and licensing notes

Keep original Stick War: Legacy files as an untouched backup. Do not redistribute extracted proprietary game assets. Store original project-created edits and documentation here; use assets only where permitted.

## Current limitation

This file is a design/specification entry. The APKM release asset has not been unpacked or modified by this commit, so Medusa is not yet playable.
