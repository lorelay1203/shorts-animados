import bpy, math, random, sys
from mathutils import Vector
from math import sin,cos,pi
b=bpy
b.ops.object.select_all(action='SELECT');b.ops.object.delete(use_global=False)
sc=b.context.scene
sc.render.engine='BLENDER_WORKBENCH'
sh=sc.display.shading
sh.light='STUDIO';sh.studiolight_rotate_z=.35
sh.color_type='OBJECT';sh.show_shadows=True;sh.shadow_intensity=.35
sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=.9;sh.curvature_valley_factor=.65
sh.cavity_ridge_factor=.7;sh.cavity_valley_factor=.7
sh.show_object_outline=False;sh.background_type='WORLD'
sc.display.render_aa='8';sc.world.color=(.16,.11,.12)
sc.view_settings.view_transform='Standard'
rng=random.Random(172)
def color(h):
    def c(v):v=int(v,16)/255;return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return tuple(c(h[i:i+2]) for i in (0,2,4))+(1,)
def obj(o,h):
    o.color=color(h)
    if o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    return o
def sphere(loc,s,h):
    b.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,location=loc)
    o=obj(b.context.object,h);o.scale=s;return o
def box(loc,s,h,r=.055):
    b.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=obj(b.context.object,h);o.dimensions=s
    b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    v=o.modifiers.new('Soft bevel','BEVEL');v.width=r;v.segments=3
    o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
def tor(loc,major,minor,h,rot=(0,0,0)):
    b.ops.mesh.primitive_torus_add(major_segments=24,minor_segments=8,location=loc,rotation=rot,major_radius=major,minor_radius=minor)
    return obj(b.context.object,h)
def empty(loc):
    o=b.data.objects.new('Pivot',None);sc.collection.objects.link(o);o.location=loc;return o
def keep(o,p):o.parent=p;return o
def local(fn,p,*a):return keep(fn(*a),p)
def align(o,a,c,r):
    d=Vector(c)-Vector(a);o.location=(Vector(c)+Vector(a))*.5;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.scale=(r,r,d.length*.5+r*.60)
def capsule(a,c,r,h):
    o=sphere((0,0,0),(1,1,1),h);align(o,a,c,r);return o
# Patio, casita and lush foliage. The space is all physical geometry.
box((0,0,-.20),(100,100,.38),'B75E4D')
for i in range(-8,9):box((i*.45,-1,-.012),(.014,5,.019),'D18068',.003)
for i in range(-5,6):box((0,i*.40,-.007),(8,.014,.018),'D18068',.003)
box((2.2,1.70,2.8),(10,.2,5.6),'74AEA9',.03)
for i in range(11):box((1.65,1.568,.35+i*.36),(9,.045,.025),'66A7A4',.008)
box((2.10,1.50,1.73),(2.85,.27,3.7),'F5DDAF')
box((2.10,1.33,1.68),(2.60,.10,3.51),'275D63')
box((2.10,1.26,2.37),(1.94,.10,1.35),'F6BB78')
for x in [1.77,2.43]:box((x,1.18,2.37),(.045,.06,1.35),'DF8D65',.015)
box((2.1,1.18,2.30),(1.95,.06,.08),'DF8D65',.016)
for x in [1.52,2.67]:box((x,1.25,.93),(.93,.055,1.15),'357580')
sphere((1.03,1.13,1.33),(.08,.05,.08),'EDC470')
# Landscape at far left
for i,col in enumerate(['C38F70','756B66','8D8E78','6DA197','8AAE92']):
    sphere((-5.8+i*1.04,4+i*.7,1.30+i*.22),(2.0,1.1,1.5),col)
def plant(x,y,z,k):
    box((x,y,z+.10*k),(.36*k,.35*k,.23*k),'DE8A63',.08*k)
    for j in range(13):
        ang=rng.random()*2*pi; a=.085+k*rng.uniform(.045,.2); h=k*rng.uniform(.2,.53)
        o=sphere((x+cos(ang)*a,y+sin(ang)*a,z+.18*k+h),(.10*k,.054*k,.18*k),rng.choice(['477A68','68A489','86B684','ACC894']))
        o.rotation_euler=(.45*cos(ang),.7*sin(ang),ang)
plant(-2.05,.73,.0,1.65);plant(2.94,.15,.0,1.35);plant(-1.82,1.14,.0,1.11)
# Simple porch chairs and narrow coffee stand.
def chair(x,col):
    box((x,.15,.57),(.88,.73,.15),col)
    box((x,.48,.87),(.88,.105,.70),col,.09)
    for dx in [-.33,.33]:
        for dy in [-.23,.26]:box((x+dx,.15+dy,.29),(.095,.095,.56),'8E5449',.028)
chair(-.93,'F0A172');chair(.86,'E7B574')
box((0,.68,.66),(.43,.51,.11),'E7B574')
for x in [-.14,.14]:box((x,.68,.33),(.06,.41,.64),'9F6658',.025)
# Design original, stylized collectible figurine characters.
class Actor:
 def __init__(self,loc,old=False):
    self.p=empty(loc);self.old=old
    self.skin='A56C51' if old else 'BA7A54'
    self.cloth='7791B5' if old else 'B64962'
    self.hair='D1B9AF' if old else '442744'
    self.head=empty((0,0,1.55));self.head.parent=self.p
    h=self.head; L=local
    L(sphere,h,(0,-.045,.01),(.425,.335,.453),self.skin)
    L(sphere,h,(0,.025,.15),(.441,.337,.38),self.hair)
    L(sphere,h,(0,-.142,-.02),(.410,.265,.415),self.skin)
    for s in [-1,1]:
        L(sphere,h,(s*.411,-.017,-.005),(.08,.073,.128),self.skin)
        L(sphere,h,(s*.425,-.066,-.057),(.038,.024,.042),'F7C979')
        L(sphere,h,(s*.198,-.386,-.12),(.081,.029,.048),'BC6861' if old else 'D58070')
    for t in range(16 if not old else 11):
        ang=t/(16 if not old else 11)*2*pi
        xx=cos(ang); yy=sin(ang)
        z=.30+(.10 if yy<0 else .045)
        rr=rng.uniform(.12,.173) if not old else rng.uniform(.09,.127)
        L(sphere,h,(.33*xx,.22*yy,z),(rr,rr*.85,rr),self.hair)
    if old:
        L(sphere,h,(.02,.22,.38),(.24,.21,.20),self.hair)
    else:
        L(sphere,h,(-.21,.09,.55),(.27,.24,.22),self.hair)
        for j in range(8):
            a=j*pi/4; L(sphere,h,(-.19+.185*cos(a),.085+.16*sin(a),.565),(.105,.11,.12),self.hair)
    self.eyes=[]
    for s in [-1,1]:
        e=L(sphere,h,(s*.148,-.385,.039),(.108,.033,.109),'FFF1DC')
        p=L(sphere,h,(s*.141,-.414,.037),(.061,.026,.081),'573A3B')
        g=L(sphere,h,(s*.139+.014,-.435,.068),(.019,.011,.025),'FFF5E5')
        self.eyes.extend([e,p,g])
        br=L(sphere,h,(s*.147,-.373,.195),(.114,.027,.030),self.hair)
        br.rotation_euler.y=s*-.12
        if old:L(tor,h,(s*.148,-.420,.034),.118,.011,'FFC97F',(pi/2,0,0))
    if old:L(box,h,(0,-.427,.055),(.071,.026,.022),'FFC97F',.008)
    L(sphere,h,(0,-.407,-.052),(.057,.068,.059),self.skin)
    L(sphere,h,(0,-.382,-.205),(.104,.018,.032),'874652')
    L(sphere,h,(0,-.396,-.197),(.067,.007,.012),'FFCEB2')
    L(sphere,self.p,(0,0,.96),(.32,.246,.40),self.cloth)
    L(sphere,self.p,(0,0,1.307),(.101,.105,.12),self.skin)
    L(sphere,self.p,(0,-.15,1.19),(.154,.097,.065),'E6A090' if not old else 'B3C5CE')
    for j in range(3):L(sphere,self.p,(0,-.245,.98+j*.07),(.021,.013,.021),'F4BE78')
    self.arms=[];self.legs=[]
    for s in [-1,1]:
        self.arms.append([L(sphere,self.p,(0,0,0),(1,1,1),self.cloth),L(sphere,self.p,(0,0,0),(1,1,1),self.skin),L(sphere,self.p,(0,0,0),(.088,.077,.078),self.skin)])
        self.legs.append([L(sphere,self.p,(0,0,0),(1,1,1),'564756' if old else '394A65'),L(sphere,self.p,(0,0,0),(1,1,1),'564756' if old else '394A65'),L(sphere,self.p,(0,0,0),(.124,.202,.089),'CA8C71' if old else 'F7CAAA')])
    self.base=[e.scale.z for e in self.eyes]
 def pose(self,f,loc,theta,seated,tilt,left,right,eyes=1,stride=0,phase=0):
    p=self.p;p.location=loc;p.rotation_euler.z=theta
    p.keyframe_insert('location',frame=f);p.keyframe_insert('rotation_euler',frame=f)
    self.head.rotation_euler=(tilt[0],tilt[1],tilt[2]);self.head.keyframe_insert('rotation_euler',frame=f)
    for oe,z0 in zip(self.eyes,self.base):
        oe.scale.z=z0*eyes;oe.keyframe_insert('scale',frame=f)
    for idx,(s,hand) in enumerate(zip([-1,1],[left,right])):
       arm,fore,palm=self.arms[idx]
       shoulder=(s*.24,0,1.15);elbow=(.54*s*.24+.46*hand[0], .53*hand[1]+.035, (hand[2]+1.14)*.5-.12)
       align(arm,shoulder,elbow,.106);align(fore,elbow,hand,.071);palm.location=hand
       thigh,shin,foot=self.legs[idx]
       hip=(s*.145,0,.76)
       knee=(s*.174,-.05-.46*seated,.42+.15*seated)
       swing=sin(phase+idx*pi)*stride; lift=max(0,cos(phase+idx*pi))*stride*.38
       ankle=(s*.188,-.018-.41*seated+swing,.14+lift)
       knee=(knee[0],knee[1]+swing*.53,knee[2]+lift*.43)
       align(thigh,hip,knee,.134);align(shin,knee,ankle,.103);foot.location=(ankle[0],ankle[1]-.068,.085+seated*.22+lift)
       for o in (arm,fore,palm,thigh,shin,foot):
          o.keyframe_insert('location',frame=f)
          if o in (arm,fore,thigh,shin):
             o.keyframe_insert('rotation_quaternion',frame=f);o.keyframe_insert('scale',frame=f)
def cup(h):
    p=empty((0,0,0))
    b.ops.mesh.primitive_cone_add(vertices=28,radius1=.083,radius2=.116,depth=.182,location=(0,0,.08))
    keep(obj(b.context.object,h),p)
    local(tor,p,(0,0,.166),.106,.013,h)
    local(sphere,p,(0,0,.165),(.099,.099,.009),'694035')
    local(tor,p,(.115,0,.073),.058,.014,h,(pi/2,0,0))
    return p
AA=Actor((-2.1,-.12,0),False); BB=Actor((.86,.19,-.22),True)
# Rain-dark teal, a small warm window, and a folded handkerchief.
box((-.57,1.49,2.40),(1.45,.19,1.75),'A8DDD2')
box((-.57,1.34,2.40),(1.30,.09,1.60),'4A7F8A')
for x in [-.89,-.25]:box((x,1.27,2.43),(.54,.084,1.36),'576D8C',.026)
box((-.57,1.23,1.56),(1.57,.22,.07),'F3CB9C')
# A single visible tear, parented to the original neighbor model.
tear=local(sphere,BB.head,(.213,-.392,-.077),(.030,.010,.049),'A8D9D9')
facial=BB.head
E=lambda x:.5-.5*cos(pi*max(0,min(1,x)))
def mix(a,c,x):return tuple(j+(k-j)*x for j,k in zip(a,c))
for f in range(1,282,2):
 t=(f-1)/20; arrive=E((t-3.05)/3.6); sit=E((t-6.28)/2.08)
 touch=E((t-6.5)/2.8); steady=E((t-8.5)/3.1)
 ax=-2.0+(1.07*arrive)+.39*sit;ay=-.36+.49*sit
 az=-.22*sit
 theta=.63+.18*arrive-.51*sit
 bx=.86-.19*steady;by=.19;bz=-.22
 blink=lambda opts: .14 if min(abs(t-z) for z in opts)<.058 else 1.
 aaL=mix((-.28,-.22,.83),(-.23,-.38,.91),sit)
 aaR=mix((.24,-.21,.85),(.67,-.37,.96),touch)
 bbL=mix(mix((-.10,-.41,1.54),(-.23,-.35,.84),E((t-2.0)/1.35)),(-.48,-.26,.97),touch)
 bbR=mix((.20,-.35,.84),(.169,-.37,.91),steady)
 nod=.31*(1-E((t-6.1)/3.1))-.05*steady
 AA.pose(f,(ax,ay,az),theta,sit,(.08+.17*touch,-.11-.10*touch,.08-.16*steady),aaL,aaR,blink([1.1,4.8,8.2,11.7]),stride=.17*sin(pi*arrive),phase=t*8)
 BB.pose(f,(bx,by,bz),-.29+.09*steady,1,(nod,.13+.12*steady,-.24*steady),bbL,bbR,blink([.6,1.8,3.25,5.4,8.8,10.7,13]),stride=0,phase=0)
 # Tear rolls on the cheek and contracts after the neighbor is comforted.
 p=E((t-.65)/2.1);q=1-E((t-6.9)/2.55)
 tear.location=(.208+.053*p,-.395+.042*p,-.050-.19*p);tear.scale=(.025*q+.001,.011*q+.001,.050*q+.001)
 tear.keyframe_insert('location',frame=f);tear.keyframe_insert('scale',frame=f)
# Cameras: an intimate opening, a revealing medium, then the gesture and resolution.
sc.frame_start=1;sc.frame_end=279;sc.render.fps=20
def cm(name, poses):
 b.ops.object.camera_add(); c=b.context.object;c.name=name;c.data.type='ORTHO'
 for fr,l,tar,z in poses:
    c.location=l;c.rotation_euler=(Vector(tar)-c.location).to_track_quat('-Z','Y').to_euler();c.data.ortho_scale=z
    c.keyframe_insert('location',frame=fr);c.keyframe_insert('rotation_euler',frame=fr);c.data.keyframe_insert('ortho_scale',frame=fr)
 return c
c1=cm('01 | Soledad',[(1,(.34,-7.6,2.15),(.82,0,1.23),2.76),(63,(.46,-7.55,2.14),(.83,0,1.21),2.62)])
c2=cm('02 | Se acerca',[(63,(-.33,-8.5,2.75),(-.49,0,1.23),5.78),(139,(.04,-8.1,2.55),(-.03,0,1.19),5.10)])
c3=cm('03 | Te acompaño',[(139,(.12,-7.22,2.36),(.055,.0,1.08),4.56),(219,(.16,-7.1,2.32),(.051,0,1.13),4.42)])
c4=cm('04 | La frase',[(219,(.1,-7.1,2.32),(.03,.0,1.57),4.89),(279,(.1,-7.0,2.31),(.03,.0,1.56),4.89)])
sc.camera=c1
for n,f,c in [('Soledad',1,c1),('Se acerca',63,c2),('Te acompaño',139,c3),('Cierre',219,c4)]:
 m=sc.timeline_markers.new(n,frame=f);m.camera=c
sc.render.resolution_x=540;sc.render.resolution_y=960;sc.render.resolution_percentage=100
sc.display.render_aa='FXAA';sc.render.image_settings.file_format='PNG'
sc.render.filepath='//frames/drama_';sc.frame_step=2;sc.view_settings.exposure=.44
b.ops.wm.save_as_mainfile(filepath=__import__('os').path.abspath('Protagonista-y-short.blend'))
b.ops.render.render(animation=True)
