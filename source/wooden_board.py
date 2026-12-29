"""Builds the parametric Wooden board node group. Imported by the other scripts."""
import bpy
def build():
    g=bpy.data.node_groups.new('Wooden board','GeometryNodeTree'); g.is_modifier=True; I=g.interface
    I.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); I.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
    def S(p,n,t,d=None,lo=None,hi=None,sub=None,tip=''):
        s=I.new_socket(n,in_out='INPUT',socket_type='NodeSocket'+t,parent=p); s.description=tip
        if sub: s.subtype=sub
        if d is not None: s.default_value=d
        if lo is not None: s.min_value=lo
        if hi is not None: s.max_value=hi
        return s
    p=I.new_panel('Size'); S(p,'Length','Float',.6,.02,10,'DISTANCE','Along the grain'); S(p,'Width','Float',.15,.01,2,'DISTANCE'); S(p,'Thickness','Float',.022,.003,.5,'DISTANCE'); S(p,'Edge radius','Float',.0016,.0002,.02,'DISTANCE','How rounded the edges are')
    p=I.new_panel('Condition'); S(p,'Seed','Int',1,0,100000,tip='A different board for each number')
    for n,d,tip in(('Edge wear',.5,'Rubbed, softened edges'),('Knocks',.5,'Dents on the broad faces. Hero, and larger ones in Standard'),('Cracks',.35,'Drying cracks from the ends. Hero only'),('Warp',.15,'Cupping, bowing and twisting'),('Tool marks',.5,'Shallow hand-plane marks'),('Saw marks',0.,'Straight lines across the grain, left by a water-powered saw. Hero only'),('Circular saw marks',0.,'Curved lines left by a large round blade. Hero only'),('Adze marks',0.,'Shallow scoops on all four long faces, from shaping by hand')): S(p,n,'Float',d,0,1,'FACTOR',tip)
    p=I.new_panel('Materials'); S(p,'Wood','Material',tip='Long grain, running along U'); S(p,'End grain','Material')
    menu=S(None,'Detail','Menu',tip='Hero for close-ups, Standard for a few metres away, Background for filling a scene')
    S(None,'Point spacing','Float',1.,1.,8.,tip='Hero only. Raise it on long boards, or when there are many of them. 4 puts the points four times further apart')
    S(None,'Taper','Float',0.,0.,.5,'DISTANCE','Cut away from two neighbouring faces at the far end, as on a table leg. 0 leaves the board straight'); S(None,'Taper start','Float',.12,0.,10.,'DISTANCE','How far along the board the taper begins')   # new settings always go last, so files made with older versions still find theirs
    X=0
    def N(t,**k):
        nonlocal X
        n=g.nodes.new(t); X+=1; n.location=((X%40)*190,-(X//40)*320)
        for a,b in k.items(): setattr(n,a,b)
        return n
    L=g.links.new; gi=N('NodeGroupInput').outputs
    def put(v,s):
        if isinstance(v,(int,float,tuple)): s.default_value=v
        else: L(v,s)
    def m(op,*a,clamp=False):
        n=N('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,v in enumerate(a): put(v,n.inputs[i])
        return n.outputs[0]
    add=lambda *a:a[0] if len(a)==1 else m('ADD',a[0],add(*a[1:]))
    mul=lambda *a:a[0] if len(a)==1 else m('MULTIPLY',a[0],mul(*a[1:]))
    sub=lambda a,b:m('SUBTRACT',a,b); div=lambda a,b:m('DIVIDE',a,b); ab=lambda a:m('ABSOLUTE',a)
    gauss=lambda t:m('EXPONENT',mul(t,t,-1.))
    clampv=lambda v,a,b:m('MINIMUM',m('MAXIMUM',v,a),b)
    def xyz(a,b,c):
        n=N('ShaderNodeCombineXYZ'); [put(v,n.inputs[i]) for i,v in enumerate((a,b,c))]; return n.outputs[0]
    def sep(v): n=N('ShaderNodeSeparateXYZ'); L(v,n.inputs[0]); return n.outputs[:3]
    def vm(op,*a):
        n=N('ShaderNodeVectorMath',operation=op)
        for v,s in zip(a,n.inputs): put(v,s)
        return n.outputs[0]
    def scale(v,k): n=N('ShaderNodeVectorMath',operation='SCALE'); L(v,n.inputs[0]); put(k,n.inputs['Scale']); return n.outputs[0]
    seed=gi['Seed']
    def rnd(i,a=0.,b=1.):
        
        if isinstance(i,int): c_=N('FunctionNodeInputInt'); c_.integer=i; i=c_.outputs[0]   # an unlinked ID means "a new number per point"
        n=N('FunctionNodeRandomValue',data_type='FLOAT'); fs=[s for s in n.inputs if s.type=='VALUE']; fs[0].default_value=a; fs[1].default_value=b; put(i,n.inputs['ID']); L(seed,n.inputs['Seed']); return n.outputs['Value'] if n.outputs['Value'].type=='VALUE' else [o for o in n.outputs if o.type=='VALUE'][0]
    ms=N('GeometryNodeMenuSwitch',data_type='INT'); ms.enum_items.clear()
    for i,n in enumerate(('Hero','Standard','Background')): ms.enum_items.new(n); ms.inputs[n].default_value=i
    L(gi['Detail'],ms.inputs[0]); lvl=ms.outputs[0]; menu.default_value='Hero'
    def pick(*v):
        n=N('GeometryNodeIndexSwitch',data_type='FLOAT'); n.index_switch_items.new(); L(lvl,n.inputs[0]); [put(x,n.inputs[i+1]) for i,x in enumerate(v)]; return n.outputs[0]
    Ln,Wd,Tk=gi['Length'],gi['Width'],gi['Thickness']; hero=pick(1.,0.,0.); mid=pick(1.,1.,0.)
    r=m('MINIMUM',gi['Edge radius'],mul(m('MINIMUM',Tk,Wd),.45)); ke=pick(4.,2.,1.)
    far=pick(gi['Point spacing'],1.,1.)
    def axis(S,*st): nm=m('MAXIMUM',m('ROUND',div(sub(S,mul(r,2.)),mul(pick(*st),far))),1.); return S,nm,add(nm,mul(ke,2.))
    ax=[axis(Ln,sub(.0018,mul(m('GREATER_THAN',add(gi['Saw marks'],gi['Circular saw marks']),0.),.0006)),.009,mul(Ln,.25)),axis(Wd,.00042,.0045,1e3),axis(Tk,.0011,.0055,1e3)]
    cu=N('GeometryNodeMeshCube'); L(xyz(Ln,Wd,Tk),cu.inputs['Size'])
    for (s,nm,n),k in zip(ax,('Vertices X','Vertices Y','Vertices Z')): L(add(n,1.),cu.inputs[k])
    pos=N('GeometryNodeInputPosition').outputs[0]
    c=[]
    for (s,nm,n),q in zip(ax,sep(pos)):
        i=m('ROUND',mul(add(div(q,s),.5),n)); t=m('MINIMUM',i,ke); mm=clampv(sub(i,ke),0.,nm); e=m('MAXIMUM',sub(sub(i,ke),nm),0.)
        c.append(sub(add(mul(div(t,ke),r),mul(div(mm,nm),sub(s,mul(r,2.))),mul(div(e,ke),r)),mul(s,.5)))
    flat=xyz(*c)
    # remember which side each face is on, and the flat position, before anything moves
    nor=N('GeometryNodeInputNormal').outputs[0]
    cf=N('GeometryNodeCaptureAttribute',domain='FACE'); cf.capture_items.new('VECTOR','Side'); L(cu.outputs[0],cf.inputs[0]); L(nor,cf.inputs['Side'])
    cp=N('GeometryNodeCaptureAttribute',domain='POINT'); cp.capture_items.new('VECTOR','Flat'); L(cf.outputs[0],cp.inputs[0]); L(flat,cp.inputs['Flat'])
    side,q=cf.outputs['Side'],cp.outputs['Flat']; x,y,z=sep(q); hx,hy,hz=(mul(a,.5) for a in(Ln,Wd,Tk))
    inner=xyz(*(clampv(v,mul(sub(h,r),-1.),sub(h,r)) for v,h in((x,hx),(y,hy),(z,hz))))
    sp=N('GeometryNodeSetPosition'); L(cp.outputs[0],sp.inputs['Geometry']); L(vm('ADD',inner,scale(vm('NORMALIZE',vm('SUBTRACT',q,inner)),r)),sp.inputs['Position'])
    # surface
    s3=xyz(rnd(1,0.,40.),rnd(2,0.,40.),rnd(3,0.,40.))
    def noise(sx,sy,sz,det,o=0.):
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.; n.inputs['Detail'].default_value=det; L(vm('ADD',vm('ADD',vm('MULTIPLY',q,(sx,sy,sz)),s3),(o,o,o)),n.inputs['Vector']); return mul(sub(n.outputs[0],.5),2.6)
    nz=ab(sep(nor)[2]); face=m('GREATER_THAN',nz,.8)
    a,b,cc=(sub(h,ab(v)) for h,v in((hx,x),(hy,y),(hz,z))); lo=m('MINIMUM',m('MINIMUM',a,b),cc); hi=m('MAXIMUM',m('MAXIMUM',a,b),cc); dist=sub(sub(add(a,b,cc),lo),hi)
    edge=gauss(div(dist,.0032)); wear=mul(edge,clampv(add(.55,mul(noise(30,30,30,2,9.),.9)),0.,1.4),gi['Edge wear'],2.,mid)
    corner=mul(gauss(div(add(a,b),.009)),gi['Edge wear'],.0018,mid)
    grain=add(mul(noise(6,38,38,2),.00016,mid),mul(noise(26,620,620,1,3.),.00003,hero))
    plane=mul(ab(m('SINE',mul(add(y,mul(noise(4,0,0,0,5.),.004)),3.14159/.031))),face,gi['Tool marks'],-.00032,mid)
    # sash saw: one line per stroke, slightly slanted, uneven in depth and worn away in patches
    ph=div(add(x,mul(y,rnd(31,-.05,.05)),mul(noise(7,2,0,1,21.),.0012)),rnd(32,.0048,.0068))
    def lines(ph,amount):   # one thin groove per saw stroke or tooth, uneven in depth and worn away in patches
        s=m('POWER',add(.5,mul(m('COSINE',mul(ph,6.28318)),-.5)),2.5)
        return mul(s,clampv(add(.5,mul(noise(95,1.2,0,2,33.),1.1)),.05,1.3),clampv(add(.75,mul(noise(5,9,0,2,41.),.8)),.15,1.),amount,-.00034,face,hero)
    # round blade: arcs of a circle whose centre sits below one edge of the board
    blade=m('MAXIMUM',rnd(33,.38,.62),mul(Wd,1.35)); yc=mul(sub(mul(m('GREATER_THAN',rnd(34),.5),2.),1.),add(mul(Wd,.5),rnd(35,.0,.08))); dy=sub(y,yc)
    arc=m('SQRT',m('MAXIMUM',sub(mul(blade,blade),mul(dy,dy)),1e-6)); pc=div(add(sub(x,arc),mul(noise(5,2,0,1,51.),.0015)),rnd(36,.0050,.0078))
    saw=m('MINIMUM',lines(ph,gi['Saw marks']),lines(pc,gi['Circular saw marks']))
    # adze: overlapping scoops with a crisp ridge between them, each tilted a little by the swing
    ny_=ab(sep(nor)[1]); onside=m('GREATER_THAN',ny_,nz); long_=m('LESS_THAN',ab(sep(nor)[0]),.6)
    ac=xyz(div(x,.046),div(add(mul(sub(1.,onside),add(y,mul(m('LESS_THAN',z,0.),3.1))),mul(onside,add(z,mul(m('SIGN',y),1.7),5.))),.062),0.)
    # smooth cells joined at one height, so neighbouring scoops meet in a ridge and never a step
    bend=N('ShaderNodeTexNoise'); bend.inputs['Scale'].default_value=1.3; bend.inputs['Detail'].default_value=1.; aq0=vm('ADD',ac,s3); L(aq0,bend.inputs['Vector'])
    bo=sep(bend.outputs['Color']); aq=vm('ADD',aq0,xyz(mul(sub(bo[0],.5),.9),mul(sub(bo[1],.5),.9),0.))
    av=N('ShaderNodeTexVoronoi',voronoi_dimensions='2D',feature='SMOOTH_F1'); av.inputs['Scale'].default_value=1.; av.inputs['Randomness'].default_value=.8; av.inputs['Smoothness'].default_value=.10; L(aq,av.inputs['Vector'])
    ad=av.outputs['Distance']; scoop=mul(sub(.42,mul(ad,ad)),add(.0022,mul(noise(6,3,0,1,61.),.0022)))
    adze=mul(sub(scoop,.0004),gi['Adze marks'],long_,clampv(div(dist,.004),.25,1.),mid)
    def knocks(cell,rmin,rmax,dep,k,i):
        v=N('ShaderNodeTexVoronoi',voronoi_dimensions='2D'); v.inputs['Scale'].default_value=1/cell
        under=mul(m('LESS_THAN',z,0.),7.3); L(vm('ADD',vm('ADD',q,xyz(under,0.,0.)),scale(s3,1.+i)),v.inputs['Vector']); cr=sep(v.outputs['Color'])
        on=m('LESS_THAN',cr[0],mul(gi['Knocks'],.9)); rad=add(rmin,mul(cr[1],cr[1],rmax-rmin)); return mul(gauss(div(mul(v.outputs['Distance'],cell),rad)),on,add(.25,mul(cr[2],.75)),dep,face,k)
    kn=m('MAXIMUM',knocks(.034,.0011,.0045,.0008,hero,0.),knocks(.13,.006,.011,.0009,mid,1.))
    # drying cracks: a small group, used six times
    k=bpy.data.node_groups.new('Drying crack','GeometryNodeTree'); K=k.interface
    for n,t in(('Flat position','Vector'),('Length','Float'),('Width','Float'),('Amount','Float'),('Seed','Int'),('Number','Int')): K.new_socket(n,in_out='INPUT',socket_type='NodeSocket'+t)
    K.new_socket('Crack',in_out='OUTPUT',socket_type='NodeSocketFloat')
    keep=(g,L,gi,seed); g2=k
    def crack_body():
        nonlocal g,L,gi,seed
        g=k; L=k.links.new; gi=N('NodeGroupInput').outputs; seed=gi['Seed']; no=mul(gi['Number'],10.)
        R=lambda j,a=0.,b=1.:rnd(add(no,float(j)+100.),a,b)
        px,py,_=sep(gi['Flat position']); s=sub(mul(m('GREATER_THAN',R(1),.5),2.),1.); ln=m('MINIMUM',mul(R(2,.025,.085),add(.7,gi['Amount']),clampv(m('SQRT',div(gi['Length'],.6)),1.,3.)),mul(gi['Length'],.4))
        t=div(sub(mul(gi['Length'],.5),mul(s,px)),ln); n=N('ShaderNodeTexNoise',noise_dimensions='2D'); n.inputs['Scale'].default_value=1.; n.inputs['Detail'].default_value=5.; L(xyz(mul(px,28.),R(3,0.,90.),0.),n.inputs['Vector'])
        c=add(mul(R(4,-.42,.42),gi['Width']),mul(sub(n.outputs[0],.5),.0045)); w=add(mul(m('POWER',m('MAXIMUM',sub(1.,t),0.),.85),mul(.0006,add(.8,gi['Amount']))),1e-6)
        out=mul(gauss(div(sub(py,c),w)),m('MINIMUM',mul(m('MAXIMUM',sub(1.,t),0.),3.),1.),m('LESS_THAN',R(5),gi['Amount'])); o=N('NodeGroupOutput'); L(out,o.inputs[0])
    crack_body(); g,L,gi,seed=keep
    cr=None
    for i in range(6):
        n=N('GeometryNodeGroup'); n.node_tree=k; L(q,n.inputs[0]); L(Ln,n.inputs[1]); L(Wd,n.inputs[2]); L(gi['Cracks'],n.inputs[3]); L(seed,n.inputs[4]); n.inputs[5].default_value=i; cr=n.outputs[0] if cr is None else m('MAXIMUM',cr,n.outputs[0])
    cr=mul(cr,hero)
    thin=m('MINIMUM',div(m('MINIMUM',Tk,Wd),.018),1.)   # thin strips get shallower damage
    h=add(grain,mul(thin,sub(add(plane,saw,adze),add(mul(wear,.0011),corner,kn,mul(cr,.0014)))))
    cw=N('GeometryNodeCaptureAttribute',domain='POINT'); [cw.capture_items.new('FLOAT',n) for n in('Height','Wear','Crack')]; L(sp.outputs[0],cw.inputs[0])
    for v,i in((h,'Height'),(wear,'Wear'),(m('MAXIMUM',cr,mul(saw,-800.)),'Crack')): L(v,cw.inputs[i])
    nx,ny=div(x,hx),div(y,hy); W=gi['Warp']
    bend=mul(W,add(mul(rnd(11,-1.,1.),Wd,.022,sub(mul(ny,ny),.33)),mul(rnd(12,-1.,1.),Ln,.006,sub(mul(nx,nx),.33)),mul(rnd(13,-1.,1.),Wd,.02,mul(nx,ny))))
    s2=N('GeometryNodeSetPosition'); L(cw.outputs[0],s2.inputs['Geometry']); slim=mul(clampv(div(sub(add(x,hx),gi['Taper start']),m('MAXIMUM',sub(Ln,gi['Taper start']),.001)),0.,1.),m('MINIMUM',gi['Taper'],mul(m('MINIMUM',Wd,Tk),.9)))   # +Y and +Z stay straight
    L(vm('ADD',scale(nor,cw.outputs['Height']),xyz(0.,mul(slim,div(sub(hy,y),Wd)),add(bend,mul(slim,div(sub(hz,z),Tk))))),s2.inputs['Offset'])
    # grain wraps round the edges without a break; ends get their own piece of log
    sx,sy,sz=sep(side); isend=m('GREATER_THAN',ab(sx),.5); isy=m('GREATER_THAN',ab(sy),.5); down=m('LESS_THAN',sz,-.5); sg=m('SIGN',sy)
    sw=lambda f,A,B:add(mul(sub(1.,f),A),mul(f,B))
    vtop=y; vside=mul(sg,add(hy,sub(hz,z))); vbot=sub(add(Wd,Tk),y); v=sw(isy,sw(down,vtop,vbot),vside)
    # wide ends sit in the middle of the log, clear of the bark; grain drifts slowly so long boards don't repeat in line
    fit=m('MINIMUM',div(.34,m('MAXIMUM',Wd,Tk)),1.); big=clampv(div(sub(Wd,.12),.15),0.,1.); drift=mul(sub(mul(m('GREATER_THAN',rnd(27),.5),2.),1.),rnd(28,.02,.045))
    u=sw(isend,add(x,rnd(21,0.,3.)),add(mul(y,fit),sw(big,rnd(22,.149,.194),.225))); v=sw(isend,add(v,rnd(23,0.,3.),mul(x,drift)),add(mul(z,fit),sw(m('GREATER_THAN',rnd(24),.5),rnd(25,.126,.18),rnd(26,.279,.324))))
    geo=s2.outputs[0]
    def store(n,val,dt,dom):
        nonlocal geo
        t=N('GeometryNodeStoreNamedAttribute',data_type=dt,domain=dom); t.inputs['Name'].default_value=n; L(geo,t.inputs['Geometry']); L(val,t.inputs['Value']); geo=t.outputs[0]
    store('UVMap',xyz(u,v,0.),'FLOAT2','CORNER')
    store('wear',clampv(mul(cw.outputs['Wear'],.55,sub(1.,cw.outputs['Crack'])),0.,.8),'FLOAT','POINT'); store('cavity',clampv(cw.outputs['Crack'],0.,1.),'FLOAT','POINT')
    for mt,f in(('Wood',None),('End grain',isend)):
        n=N('GeometryNodeSetMaterial'); L(geo,n.inputs['Geometry']); L(gi[mt],n.inputs['Material']); geo=n.outputs[0]
        if f is not None: L(f,n.inputs['Selection'])
    n=N('GeometryNodeSetShadeSmooth'); L(geo,n.inputs[0]); L(m('GREATER_THAN',mid,.5),n.inputs['Shade Smooth'] if 'Shade Smooth' in n.inputs else n.inputs[2]); geo=n.outputs[0]
    L(geo,N('NodeGroupOutput').inputs[0]); return g
def new(name,g,col,**k):
    o=bpy.data.objects.new(name,bpy.data.meshes.new(name)); col.objects.link(o); md=o.modifiers.new('Wooden board','NODES'); md.node_group=g; setin(md,**k); return o
def setin(md,**k):
    ids={s.name:s.identifier for s in md.node_group.interface.items_tree if s.item_type=='SOCKET' and s.in_out=='INPUT'}
    for n,v in k.items(): getattr(md.properties.inputs,ids[n.replace('_',' ')]).value=v
