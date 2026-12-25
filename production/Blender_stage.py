"""Build the Chateau blocking stage in a fresh Blender process. This replaces the current scene."""
import bpy,math,json
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=12
sc.render.fps=24
sc.frame_start=1
sc.frame_end=43200
sc.render.resolution_x=854
sc.render.resolution_y=480
sc.render.resolution_percentage=100
sc.world=bpy.data.worlds.new('Blue hour')
sc.world.color=(.13,.17,.24)
def mat(name,c,metal=0,glow=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
 b=m.node_tree.nodes.get("Principled BSDF")
 b.inputs["Base Color"].default_value=(*c,1);b.inputs["Metallic"].default_value=metal;b.inputs["Roughness"].default_value=.36
 if glow:b.inputs["Emission Color"].default_value=(*c,1);b.inputs["Emission Strength"].default_value=glow
 return m
wal=mat('Walnut',(.17,.06,.027));oak=mat('Worn oak',(.34,.16,.07));cream=mat('Plaster',(.78,.634,.45));ink=mat('Ebony',(.027,.04,.044));b=mat('Patinated brass',(.7,.384,.09),.78);fir=mat('Fir',(.024,.137,.078));wine=mat('Cranberry',(.38,.019,.043));linen=mat('Linen',(.91,.88,.72));blue=mat('Card',(.16,.45,.77));glass=mat('Frost',(.52,.73,1),0,1.6);lamp=mat('Bulbs',(1,.56,.15),0,4)
def layer(name):
 global col
 col=bpy.data.collections.new(name);sc.collection.children.link(col)
def obj(o,n,m=None):
 o.name=n
 for old in list(o.users_collection):old.objects.unlink(o)
 col.objects.link(o)
 if m:o.data.materials.append(m)
 return o
def box(n,p,d,m,bevel=.012):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=obj(bpy.context.object,n,m);o.dimensions=d
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  a=o.modifiers.new('soft edges','BEVEL');a.width=bevel;a.segments=2
 return o
def ball(n,p,d,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1,location=p);o=obj(bpy.context.object,n,m);o.scale=d
 for f in o.data.polygons:f.use_smooth=True
 return o
def cyl(n,p,r,h,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=36,radius=r,depth=h,location=p);return obj(bpy.context.object,n,m)
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(p,t,w,size,color):
 bpy.ops.object.light_add(type='AREA',location=p);o=obj(bpy.context.object,'Soft source');o.data.energy=w;o.data.shape='DISK';o.data.size=size;o.data.color=color;aim(o,t)
def cam(n,p,t,f):
 bpy.ops.object.camera_add(location=p);o=obj(bpy.context.object,n);o.data.lens=f;o.data.clip_start=.03;aim(o,t);return o
layer('01 / Hall and dining shell')
box('Floor',(0,0,-.08),(10,13,.16),oak)
for x in [-5,5]:
 box('Side wall',(x,0,2.3),(.16,13,4.6),cream)
 box('Wainscot',(x*.978,0,.56),(.1,13,1.12),wal)
 box('Dado rail',(x*.97,0,1.13),(.15,13,.09),oak)
for y in [-4.5,-1,2.5,5]:
 box('Leaded glass',(4.9,y,2.48),(.04,1.85,2.5),glass)
 for k in [-.92,0,.92]:box('Mullion',(4.83,y+k,2.48),(.12,.064,2.56),wal)
 for z in [1.23,2.48,3.73]:box('Transom',(4.83,y,z),(.12,1.92,.08),wal)
box('Far wall',(0,6.5,2.3),(10,.15,4.6),cream)
box('Entry door',(0,6.38,1.51),(1.83,.13,3.02),wal)
for x in [-.39,.39]:
 for z in [.7,2.12]:box('Door panel',(x,6.29,z),(.65,.06,1.13),glass if z>1 else oak)
ball('Door knob',(.73,6.18,1.14),(.067,)*3,b)
for x in [-2.93,2.93]:
 box('Pier',(x*1.22,1.45,2.3),(2.84,.24,4.6),wal)
 box('Casing',(x*.738,1.45,1.66),(.18,.4,3.32),oak)
box('Header',(0,1.45,3.91),(5,.35,1.38),wal)
for i in range(13):
 h=(i+1)*.17
 box('Stair',(-3.6,2+i*.3,h/2),(1.65,.31,h),wal)
 box('Tread',(-3.6,2+i*.3,h),(1.69,.32,.05),oak)
 cyl('Baluster',(-2.84,2+i*.3,h+.43),.032,.86,wal)
rail=box('Handrail',(-2.84,3.8,2.06),(.10,4.36,.11),oak);rail.rotation_euler.x=math.atan(.17/.3)
layer('02 / Desk and hero props')
box('Reception',(2.45,3.56,.5),(2.7,.88,1),wal);box('Desk rim',(2.45,3.56,1.03),(2.82,.96,.06),oak)
cyl('Bell foot',(1.65,3.29,1.08),.103,.04,ink);ball('Brass bell',(1.65,3.29,1.11),(.085,.085,.069),b)
cyl('Plunger',(1.65,3.29,1.19),.01,.051,b);cyl('Button',(1.65,3.29,1.218),.027,.01,b)
box('Wish card',(1.43,3.35,1.063),(.156,.10,.005),blue,.001)
layer('03 / Dining room - first twelve covers')
box('Rug',(0,-2.4,.012),(4.5,6.1,.024),wine)
box('Table',(0,-2.4,.77),(1.45,5.3,.1),wal);box('Runner',(0,-2.4,.829),(.49,5.36,.016),linen)
for x in [-1,1]:
 for y in [-4.8,0]:box('Table leg',(x*.58,y,.4),(.105,.105,.8),wal)
 for i in range(6):
  y=-4.55+i*.86
  box('Seat',(x*1.04,y,.48),(.48,.5,.085),fir)
  box('Back',(x*1.28,y,.77),(.064,.5,.66),wal)
  for dx in [-.19,.19]:
   for dy in [-.19,.19]:box('Leg',(x*1.04+dx,y+dy,.24),(.047,.047,.48),wal)
  cyl('Plate',(x*.48,y,.835),.164,.026,linen);cyl('Rim',(x*.48,y,.85),.138,.005,b);cyl('Plate well',(x*.48,y,.854),.13,.006,linen)
  box('Napkin',(x*.48,y,.863),(.17,.065,.01),fir)
for y in [-4,-2.4,-.8]:
 cyl('Candle holder',(0,y,.96),.04,.26,b);cyl('Beeswax',(0,y,1.18),.021,.2,linen)
 ball('Flame proxy',(0,y,1.31),(.015,.015,.041),lamp)
layer('04 / Christmas - disable in June')
for j in range(4):
 bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=1.02-j*.18,radius2=0,depth=1.56,location=(-3.4,-.36,1.02+j*.62));obj(bpy.context.object,'Tree',fir)
 for i in range(14):
  a=i*math.pi/7+j;rad=(1.02-j*.18)*.86
  ball('Light',(-3.4+rad*math.sin(a),-.36+rad*math.cos(a),.48+j*.62),(.036,)*3,lamp if i%2 else b)
for i in range(31):ball('Garland',(-2.12+i*.141,1.23,3.26-.14*math.sin(i*math.pi/15)),(.11,.12,.12),fir)
layer('05 / Scale marks - hide for clean plates')
for name,x,y,h,m in [('Nicole',-.86,.52,1.69,wine),('Will',.86,.52,1.81,ink)]:
 cyl(name+' proxy',(x,y,h*.438),.207,h*.876,m);ball(name+' eyeline',(x,y,h-.106),(.11,.105,.14),m)
ball('Oscar body',(2.14,3.49,1.23),(.26,.18,.17),cream);ball('Oscar head',(2,3.36,1.42),(.124,)*3,cream)
layer('06 / Camera and light')
light((4.5,-1,3.3),(0,-2,1),460,4,(.62,.76,1));light((-2,-3.7,4.1),(0,0,.65),690,4,(1,.72,.46));light((.2,4.8,3.8),(2.3,3.5,.86),450,2.1,(1,.74,.5))
sc.camera=cam('01 / Arch master',(0,-6.27,1.52),(0,.75,1.41),27)
cam('02 / Bell',(1.24,2.3,1.46),(1.84,3.38,1.29),54)
cam('03 / Two shot',(-.13,-2.22,1.55),(0,.5,1.51),40)
cam('04 / Table reverse',(0,1.22,1.63),(0,-2.88,.94),25)
cam('05 / Oscar low',(1.86,2.4,1.21),(2,3.44,1.34),48)
for q in json.loads((root/'Queue.json').read_text(encoding='utf8')):
 sc.timeline_markers.new(q['id']+' '+q['location']+' '+q['title'],frame=(int(q['id'][1:])-1)*360+1)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
  area.spaces.active.shading.color_type='MATERIAL'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Chateau.blend'),compress=True)
