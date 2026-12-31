# Wooden board: notes for AI agents

One adjustable wooden board, from a thin strip to a beam. It's made for Blender only, with geometry nodes. `README.md` explains every setting to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Wooden board.blend` | The adjustable model. The node group is called `Wooden board` |
| `asset.json` | The version. It needs no other repositories. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Wooden board.blend", link=False) as (src, dst):
    dst.node_groups = ["Wooden board"]
group = dst.node_groups[0]
obj = bpy.data.objects.new("My piece", bpy.data.meshes.new("My piece"))
bpy.context.scene.collection.objects.link(obj)
mod = obj.modifiers.new("Wooden board", "NODES")
mod.node_group = group
ids = {s.name: s.identifier for s in group.interface.items_tree
       if s.item_type == "SOCKET" and s.in_out == "INPUT"}
settings = {"Length": 1.2, "Width": 0.2, "Thickness": 0.025, "Adze marks": 0.8, "Tool marks": 0.0}
for name, value in settings.items():
    getattr(mod.properties.inputs, ids[name]).value = value
```

- Set values through `modifier.properties.inputs`, as above. In Blender 5.3 the older `modifier["Socket_2"]` way fails.
- Find inputs by name, not number. The numbers can change between versions.
- Units are metres, and angles are radians.

## What to rely on

- **Origin:** the centre of the board. Length runs along X, width along Y and thickness along Z.
- **Materials:** two slots, `Wood` and `End grain`. The files hold plain placeholders on purpose. The shape never includes a finish. [Oak wood](https://github.com/StoryUniverseStudio/wood-oak) is made to go with it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Detail levels:** Hero, Standard and Background share the same names, sizes and origins, so they can be swapped.
- **Attributes:** `wear` for rubbed edges and `cavity` for cracks, both on points. Grain runs along U.
- **Tool marks** (the hand plane) starts at 0.5. Set it to 0 when you use saw or adze marks.
- **Cracks and saw marks** only show at Hero. Adze marks show at Standard too.
- **Taper** thins the +X end. The +Y and +Z faces stay straight, so point those outwards on a table leg.
- **Point spacing** makes Hero lighter. About 2.5 suits a floor seen close up, and 4 a wall. It's added last in the source, so files made with older versions still find their settings.
- **Hero is heavy on large boards.** Use Standard or Background for boards over 2 m if you can.
- **The Hero boards are split into two files** to stay under GitHub's size limit.

## Change it

The script is `wooden-board/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Common sizes are `presets` in `asset.json`. Look at it close up and from a few metres away, at all three detail levels.
