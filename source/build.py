"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

Edit the shape in wooden_board.py, or the ready-made sizes below. Don't edit the ready-made files by hand.
"""
import bpy, bmesh, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import wooden_board as model

NAME = 'Wooden board'
MATERIALS = {'Wood': ((.36, .22, .12), 0, .6), 'End grain': ((.26, .15, .08), 0, .6)}   # socket: (base colour, metallic, roughness), plain placeholders only
DEFAULT = {}
ALL, LIGHT = ('Hero', 'Standard', 'Background'), ('Standard', 'Background')
READY_MADE = [   # name, settings, levels
    ('Wooden board 300 x 100 x 20', dict(Seed=1, Length=0.3, Width=0.1, Thickness=0.02), ALL),
    ('Wooden board 600 x 150 x 25', dict(Seed=2, Length=0.6, Width=0.15, Thickness=0.025), ALL),
    ('Wooden board 1000 x 200 x 25', dict(Seed=3, Length=1.0, Width=0.2, Thickness=0.025), ALL),
    ('Riven board 1524 x 152 x 13', dict(Seed=4, Length=1.524, Width=0.1524, Thickness=0.0127, Tool_marks=0.0, Edge_wear=0.6, Knocks=0.2, Warp=0.3, Cracks=0.6), ALL),
    ('Mill board 3658 x 305 x 25', dict(Seed=5, Length=3.6576, Width=0.3048, Thickness=0.0254, Saw_marks=0.8, Tool_marks=0.0, Edge_wear=0.25, Knocks=0.25), LIGHT),
    ('Adzed board 600 x 200 x 30', dict(Seed=7, Length=0.6, Width=0.2, Thickness=0.03, Adze_marks=0.8, Tool_marks=0.0, Edge_wear=0.5, Knocks=0.1), ALL),
    ('Circular-sawn board 600 x 200 x 25', dict(Seed=8, Length=0.6, Width=0.2, Thickness=0.025, Circular_saw_marks=1.0, Tool_marks=0.0, Edge_wear=0.2, Knocks=0.15), ALL),
    ('Hewn beam 2438 x 203 x 203', dict(Seed=9, Length=2.4384, Width=0.2032, Thickness=0.2032, Adze_marks=1.0, Tool_marks=0.0, Edge_wear=0.7, Knocks=0.2, Edge_radius=0.004, Cracks=0.7), LIGHT),
    ('Long mill board 4877 x 356 x 25', dict(Seed=6, Length=4.8768, Width=0.3556, Thickness=0.0254, Saw_marks=0.8, Tool_marks=0.0, Edge_wear=0.25, Knocks=0.25), LIGHT),
]
FILES = [('Hero', 'Hero', lambda n: not n.startswith(('Adzed', 'Circular'))), ('Hero tool finishes', 'Hero', lambda n: n.startswith(('Adzed', 'Circular'))),
         ('Standard', 'Standard', lambda n: True), ('Background', 'Background', lambda n: True)]   # file suffix, level, which ready-made pieces


def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.length_unit = 'MILLIMETERS'; mats = {}
    for n, (c, metal, rough) in MATERIALS.items():
        m = bpy.data.materials.new(n); m.use_nodes = True; m.diffuse_color = (*c, 1); b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough; mats[n] = m
    return s, mats


def save(suffix=''):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{NAME}{suffix}.blend'), compress=True, relative_remap=True)


sockets = lambda mats: {n.replace(' ', '_'): m for n, m in mats.items()}
s, mats = fresh(); g = model.build(); g.asset_mark()
o = model.new(NAME, g, s.collection, Detail='Standard', **sockets(mats), **DEFAULT); o.asset_mark(); save()
for suffix, level, wanted in FILES:
    s, mats = fresh(); g = model.build(); col = bpy.data.collections.new(NAME + 's'); s.collection.children.link(col); y = 0
    for i, (n, settings, levels) in enumerate(READY_MADE):
        if level not in levels or not wanted(n): continue
        k = {'Seed': i + 1, **settings}; o = model.new(n, g, col, Detail=level, **sockets(mats), **k); bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        order = [list(mats).index(m.name) if m else 0 for m in me.materials]; idx = [order[p.material_index] if order else 0 for p in me.polygons]
        o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old); me.name = n; me.materials.clear(); [me.materials.append(m) for m in mats.values()]
        me.polygons.foreach_set('material_index', idx); me.uv_layers.active = me.uv_layers['UVMap']; me.update()
        bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True) * 1e6; bm.free()
        o.location = (0, y, k.get('Arm_2', 0)); y += max(o.dimensions.y, .02) + .03; o.asset_mark()
        print('BAKED', level, n, len(me.polygons), 'faces', [round(v * 1000, 1) for v in o.dimensions], 'mm, gaps', gaps, f'volume {vol:.2f} cm3', 'INVALID' if me.validate() else 'ok')
        if gaps or vol <= 0: sys.exit(f'{n} is not a closed surface')
    for x in list(bpy.data.node_groups): bpy.data.node_groups.remove(x)
    save(f' - {suffix}')
