# Wooden board

One adjustable board for Blender. Make it any size, from a thin strip to a beam, and take it from freshly planed to very old. Use any wood you like.

![A loose stack of oak boards](images/preview.jpg)

- **Real geometry:** worn edges, dents, cracks, saw marks and warp are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **Endless variations:** every Seed number gives a different board
- **CC0:** free for anything, with no credit needed

## Quick start

1. Download this repository, or just the file you need.
2. **For an adjustable board,** open `Wooden board.blend`, or append the **Wooden board** object to your scene. Select it and change the settings in its Geometry Nodes modifier.
3. **For a ready-made board,** append one from the Hero, Standard or Background file.
4. Replace the two placeholder materials with your own wood.

Made and tested in Blender 5.3. Older versions haven't been tested.

## Settings

| Setting | What it does | Range |
|---|---|---|
| Length, Width, Thickness | The size, without stretching the grain | Up to 10 × 2 × 0.5 m |
| Edge radius | How rounded the edges are | 0.2 to 20 mm |
| Seed | A different board for each number | Any whole number |
| Edge wear | Rubbed, softened edges and corners | 0 to 1 |
| Knocks | Dents on the two broad faces | 0 to 1 |
| Cracks | Drying cracks running in from the ends | 0 to 1 |
| Warp | Cupping, bowing and twisting | 0 to 1 |
| Tool marks | Shallow marks from a hand plane | 0 to 1 |
| Saw marks | Lines across the grain from a water-powered saw | 0 to 1 |
| Wood, End grain | The two materials | |
| Detail | Hero, Standard or Background | |

### Any size

![A beam, a wide board, a thin strip and a small block](images/sizes.jpg)

### Any condition

![New at the back, used in the middle, very old at the front](images/conditions.jpg)

| Look | Edge wear | Knocks | Cracks | Warp | Tool marks | Saw marks |
|---|---|---|---|---|---|---|
| Freshly planed | 0.05 | 0 | 0 | 0.05 | 0.6 | 0 |
| Used (the default) | 0.5 | 0.5 | 0.35 | 0.15 | 0.5 | 0 |
| Very old | 1 | 1 | 0.95 | 0.6 | 0.2 | 0 |
| Fresh from a water mill | 0.2 | 0.15 | 0.4 | 0.05 | 0 | 1 |

### Saw marks

![Saw marks across a milled board](images/saw-marks.jpg)

## Ready-made boards

| Board | Size | Good for | Levels |
|---|---|---|---|
| Wooden board | 300 × 100 × 20 mm | Boxes, small furniture | All |
| Wooden board | 600 × 150 × 25 mm | Furniture | All |
| Wooden board | 1000 × 200 × 25 mm | Furniture, shelves | All |
| Riven board | 5 ft × 6 in × ½ in (1524 × 152 × 13 mm) | Older cladding | All |
| Mill board | 12 ft × 12 in × 1 in (3658 × 305 × 25 mm) | Floors, walls, barns | Standard, Background |
| Long mill board | 16 ft × 14 in × 1 in (4877 × 356 × 25 mm) | Larger buildings | Standard, Background |

![The long mill board, mill board and riven board](images/long-boards.jpg)

Names, sizes and origins match in every file, so you can swap one level for another.

## Detail levels

![Hero at the back, Standard in the middle, Background at the front](images/detail-levels.jpg)

| Level | File | Faces on a 600 × 150 × 25 mm board | Shows |
|---|---|---|---|
| Hero | `Wooden board - Hero.blend` | About 280,000 | Everything |
| Standard | `Wooden board - Standard.blend` | About 7,000 | Shape, warp, edge wear and larger dents |
| Background | `Wooden board - Background.blend` | 90 | Shape and warp |

![Close-up at Hero detail](images/close-up.jpg)

## Good to know

- **Cracks and saw marks only appear at Hero.**
- **Hero gets heavy on large boards.** A 12 ft mill board would be millions of faces, which is why the mill boards come without it. For a close-up, use Hero on a shorter piece.
- **Dents only appear on the two broad faces,** so the sides of a square beam stay smooth.

## Using your own wood

- The UV map is called `UVMap`. One UV unit is 1 metre, and grain runs along U.
- **End grain** is laid out for a picture of a whole log end that repeats every 45 cm.
- Two point attributes, from 0 to 1, are there for your material to use: `wear` for rubbed edges and `cavity` for cracks.

## Textures

None are included. The oak in these pictures was made from the textures below, by [ambientCG](https://ambientcg.com/), released under CC0. Its colours were adjusted.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Boards | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.1.1:** finer saw marks, new pictures and a fuller readme
- **1.1.0:** saw marks, mill and riven boards, longer cracks on long boards, and grain that doesn't visibly repeat
- **1.0.0:** first version
