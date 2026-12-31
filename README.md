# Wooden board

One adjustable board for Blender. Make it any size, from a thin strip to a beam, and take it from freshly planed to very old. Use any wood you like.

![A loose stack of oak boards](images/preview.jpg)

- **Real geometry:** worn edges, dents, cracks, tool marks and warp are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **Endless variations:** every Seed number gives a different board
- **CC0:** free for anything, with no credit needed

## Quick start

1. Download this repository, or just the file you need.
2. **For an adjustable board,** open `Wooden board.blend`, or append the **Wooden board** object to your scene. Select it and change the settings in its Geometry Nodes modifier.
3. **For a common size,** use the settings under [Common sizes](#common-sizes).
4. Replace the two placeholder materials with [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), which is what the pictures here show, or with your own.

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
| Saw marks | Straight lines across the grain from a water-powered saw | 0 to 1 |
| Circular saw marks | Curved lines from a large round blade | 0 to 1 |
| Adze marks | Shallow scoops on all four long faces, from shaping by hand | 0 to 1 |
| Point spacing | Hero only. Raise it on long boards, or when there are many, to keep files small. 4 puts the points four times further apart | 1 to 8 |
| Taper | Cuts wood away from two neighbouring faces towards the far end, as on a table leg | 0 to 50 cm |
| Taper start | How far along the board the taper begins | 0 to 10 m |
| Wood, End grain | The two materials | |
| Detail | Hero, Standard or Background | |

### Any size

![A beam, a wide board, a thin strip and a small block](images/sizes.jpg)

### Any condition

![New at the back, used in the middle, very old at the front](images/conditions.jpg)

| Look | Edge wear | Knocks | Cracks | Warp |
|---|---|---|---|---|
| New | 0.05 | 0 | 0 | 0.05 |
| Used (the default) | 0.5 | 0.5 | 0.35 | 0.15 |
| Very old | 1 | 1 | 0.95 | 0.6 |

### Any tool

Set one of these and leave the others at 0. Tool marks starts at 0.5, so turn it down when you use another finish.

| Finish | Setting | Try |
|---|---|---|
| Hand plane | Tool marks | 0.6 |
| Water-powered straight saw | Saw marks | 0.8 to 1 |
| Circular saw | Circular saw marks | 0.8 to 1 |
| Adze | Adze marks | 0.8 for a board, 1 for a beam |

**Straight saw**

![Straight saw marks across a board](images/saw-marks.jpg)

**Circular saw**

![Curved saw marks across a board](images/circular-saw-marks.jpg)

**Adze**

![An adzed board in front of a hewn beam](images/adze-marks.jpg)

## Common sizes

These are settings, not finished files. Each one is under `presets` in [asset.json](asset.json), so you can set the same numbers yourself, or have a finished shape made. For that you need [Asset format](https://github.com/StoryUniverseStudio/asset-format) in a folder beside this one:

```
blender -b --factory-startup --python-exit-code 1 -P ../asset-format/compile.py -- asset.json --library .. --make "wooden-board-300-x-100-x-20:Hero"
```

| Board | Size | Good for | Levels |
|---|---|---|---|
| Wooden board | 300 × 100 × 20 mm | Boxes, small furniture | All |
| Wooden board | 600 × 150 × 25 mm | Furniture | All |
| Wooden board | 1000 × 200 × 25 mm | Furniture, shelves | All |
| Riven board | 5 ft × 6 in × ½ in (1524 × 152 × 13 mm) | Older cladding | All |
| Adzed board | 600 × 200 × 30 mm | Hand-made furniture, rough floors | All |
| Circular-sawn board | 600 × 200 × 25 mm | Later milled timber | All |
| Hewn beam | 8 ft × 8 in × 8 in (2438 × 203 × 203 mm) | Posts, beams, barn frames | Standard, Background |
| Mill board | 12 ft × 12 in × 1 in (3658 × 305 × 25 mm) | Floors, walls, barns | Standard, Background |
| Long mill board | 16 ft × 14 in × 1 in (4877 × 356 × 25 mm) | Larger buildings | Standard, Background |

![The long mill board, mill board and riven board](images/long-boards.jpg)

Names, sizes and origins match at every level, so you can swap one level for another.

## Detail levels

![Hero at the back, Standard in the middle, Background at the front](images/detail-levels.jpg)

| Level | Faces on a 600 × 150 × 25 mm board | Shows |
||---|---|---|
| Hero | About 280,000 | Everything |
| Standard | About 7,000 | Shape, warp, edge wear, adze marks and larger dents |
| Background | 90 | Shape and warp |

![Close-up at Hero detail](images/close-up.jpg)

## Good to know

- **Cracks and both kinds of saw marks only appear at Hero.** Adze marks also show at Standard.
- **Hero gets heavy on large boards.** A 12 ft mill board would be millions of faces, which is why the mill boards and the hewn beam come without it. For a close-up, use Hero on a shorter piece.
- **Dents only appear on the two broad faces,** and saw marks do too. Adze marks cover all four long sides.

## Using your own wood

- The UV map is called `UVMap`. One UV unit is 1 metre, and grain runs along U.
- **End grain** is laid out for a picture of a whole log end that repeats every 45 cm.
- Two point attributes, from 0 to 1, are there for your material to use: `wear` for rubbed edges and `cavity` for cracks.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The oak in these pictures is [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), made from the textures below, by [ambientCG](https://ambientcg.com/), released under CC0. Its colours were adjusted.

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

- **1.5.0:** finished files are no longer stored here. Their settings are under `presets` in `asset.json`, and [Asset format](https://github.com/StoryUniverseStudio/asset-format) makes them. The script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The adjustable file is the same
- **1.4.0:** adds Taper and Taper start, for table legs. They are off by default, so the ready-made pieces are the same
- **1.3.0:** adds Point spacing. At its default of 1, nothing changes, so the ready-made pieces are the same
- **1.2.3:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.2.2:** adds asset.json, which lists the version and what this needs
- **1.2.1:** build scripts and notes for AI agents
- **1.2.0:** circular saw marks, adze marks, and three new ready-made pieces
- **1.1.1:** finer saw marks, new pictures and a fuller readme
- **1.1.0:** saw marks, mill and riven boards, longer cracks on long boards, and grain that doesn't visibly repeat
- **1.0.0:** first version
