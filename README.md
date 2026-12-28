# Wooden board

One adjustable board for Blender: any size, from freshly planed to very old, in any wood you like.

![Three boards: new, used and very old](images/preview.jpg)

## Files

| File | What it is |
|---|---|
| `Wooden board.blend` | The adjustable board |
| `Wooden board - Hero.blend` | Four ready-made boards for close-ups |
| `Wooden board - Standard.blend` | All six ready-made boards, for a few metres away |
| `Wooden board - Background.blend` | The same six, for filling a scene |

### Ready-made boards

| Board | Size | Good for | Levels |
|---|---|---|---|
| Wooden board | 300 × 100 × 20 mm | Boxes, small furniture | All |
| Wooden board | 600 × 150 × 25 mm | Furniture | All |
| Wooden board | 1000 × 200 × 25 mm | Furniture, shelves | All |
| Riven board | 5 ft × 6 in × ½ in (1524 × 152 × 13 mm) | Older cladding | All |
| Mill board | 12 ft × 12 in × 1 in (3658 × 305 × 25 mm) | Floors, walls, barns | Standard, Background |
| Long mill board | 16 ft × 14 in × 1 in (4877 × 356 × 25 mm) | Larger buildings | Standard, Background |

Names, sizes and origins match in every file, so you can swap one level for another. The two mill boards would be millions of faces at Hero, so make those from the adjustable board when you need a close-up.

![The three long boards](images/long-boards.jpg)

## Settings

Link or append **Wooden board**, then change these on its Geometry Nodes modifier:

| Setting | What it does |
|---|---|
| Length, Width, Thickness | The size, without stretching the grain |
| Edge radius | How rounded the edges are |
| Seed | A different board for each number |
| Edge wear, Knocks, Cracks, Warp, Tool marks | The board's condition, from 0 to 1 |
| Saw marks | Straight lines across the grain, left by a water-powered saw. For a freshly milled board, try Saw marks at 0.8 and Tool marks at 0 |
| Wood, End grain | The two materials |
| Detail | Hero, Standard or Background |

![A beam, a wide board, a thin strip and a block](images/sizes.jpg)

![Saw marks on a milled board](images/saw-marks.jpg)

## Detail levels

![Hero at the back, Standard in the middle, Background at the front](images/detail-levels.jpg)

| Level | Faces on a 600 × 150 × 25 mm board | Shows |
|---|---|---|
| Hero | About 280,000 | Everything |
| Standard | About 7,000 | Shape, warp, edge wear and larger dents, but no cracks or saw marks |
| Background | 90 | Shape and warp |

Hero faces grow with the size of the board, so keep it for boards near the camera. Dents only appear on the two broad faces.

![Close-up at Hero detail](images/close-up.jpg)

## Materials

The board comes with two plain placeholder materials. For oak, use [wood-oak](https://github.com/StoryUniverseStudio/wood-oak).

To use your own, note that the UV map is called `UVMap`, 1 UV unit is 1 metre, and grain runs along U. The board also provides two point attributes, from 0 to 1: `wear` for rubbed edges and `cavity` for cracks.

## Textures

None are included. The pictures use [wood-oak](https://github.com/StoryUniverseStudio/wood-oak), which credits the original textures.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).
