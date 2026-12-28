#@ 1 | La versión fea: cajas
import bpy, math, random
from mathutils import Vector
random.seed(7)

# Borra la escena y empieza de cero cada vez que pulsas Play
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
for grupo in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
    for d in list(grupo): grupo.remove(d)
escena = bpy.context.scene
mundo = bpy.data.worlds.new("Mundo"); escena.world = mundo; mundo.use_nodes = True
fondo = next(n for n in mundo.node_tree.nodes if n.type == "BACKGROUND")
fondo.inputs[0].default_value = (0.25, 0.55, 0.95, 1)

def principal(m): return next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
def material(nombre, color, rugoso=0.7, metal=0.0, brillo=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; b = principal(m)
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rugoso
    b.inputs["Metallic"].default_value = metal
    b.inputs["Emission Color"].default_value = (*color, 1)
    b.inputs["Emission Strength"].default_value = brillo
    return m
def malla(nombre, vertices, caras, mat, padre=None, suave=False):
    m = bpy.data.meshes.new(nombre); m.from_pydata(vertices, [], caras); m.materials.append(mat)
    if suave: m.shade_smooth()
    o = bpy.data.objects.new(nombre, m); escena.collection.objects.link(o); o.parent = padre
    return o
def caja(nombre, lugar, tam, mat, padre=None):
    v = [(a*tam[0]/2, b*tam[1]/2, c*tam[2]/2) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    o = malla(nombre, v, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, padre)
    o.location = lugar; return o
def cilindro(nombre, lugar, r1, r2, alto, mat, padre=None, lados=40):
    c = [(math.cos(2*math.pi*i/lados), math.sin(2*math.pi*i/lados)) for i in range(lados)]
    v = [(x*r1, y*r1, -alto/2) for x, y in c] + [(x*r2, y*r2, alto/2) for x, y in c]
    f = [(i, (i+1) % lados, (i+1) % lados+lados, i+lados) for i in range(lados)] + [tuple(range(lados-1, -1, -1)), tuple(range(lados, 2*lados))]
    o = malla(nombre, v, f, mat, padre); o.location = lugar; return o

ROJO = material("Rojo", (0.55, 0.03, 0.02))
BLANCO = material("Blanco", (0.8, 0.78, 0.7))
MADERA = material("Madera", (0.30, 0.13, 0.05))
ROCA = material("Roca", (0.10, 0.10, 0.11), 0.9)
AGUA = material("Agua", (0.01, 0.18, 0.75))

barco = bpy.data.objects.new("Barco", None); escena.collection.objects.link(barco); barco.rotation_euler = (0, 0, -0.45)
caja("Fea casco", (0, 0, 0.4), (3, 7, 1.6), ROJO, barco)
caja("Fea cabina", (0, 1.6, 2.2), (2, 2, 2), BLANCO, barco)
caja("Fea faro", (-9, 26, 6), (2.5, 2.5, 14), BLANCO)
caja("Mar", (0, 60, -0.5), (300, 200, 1), AGUA)

sol = bpy.data.objects.new("Sol", bpy.data.lights.new("Sol", "SUN")); escena.collection.objects.link(sol)
sol.rotation_euler = (0.8, 0, 0.6); sol.data.energy = 3
camara = bpy.data.objects.new("Camara", bpy.data.cameras.new("Camara")); escena.collection.objects.link(camara)
camara.location = (3.6, -17, 4.2); camara.data.lens = 26; camara.data.sensor_fit = "VERTICAL"
camara.rotation_euler = (Vector((0, 3, 5.6)) - camara.location).to_track_quat("-Z", "Y").to_euler()
escena.camera = camara
escena.render.resolution_x, escena.render.resolution_y = 1080, 1920

#@ 2 | Modelado procedural
for o in list(bpy.data.objects):
    if o.name.startswith("Fea"): bpy.data.objects.remove(o)

# El casco: cada punto sale de una fórmula. a lo largo (0 popa, 1 proa), b de abajo (0) a arriba (1)
def casco(a, b, lado, fuera=0.0):
    ancho = 1.75*(1 - max(0, (a-0.4)/0.6)**2.3)*(0.85+0.15*min(1, a/0.3))
    alto = 1.25 + 1.1*max(0, (a-0.4)/0.6)**2
    x = ancho*math.sin(min(1, b)*math.pi/2)**0.6 + fuera
    return (lado*x, 3.8 - 7.8*a - 0.7*b*a**4, -0.8 + (alto+0.8)*b)

TABLAS, TROZOS = 8, 36      # cuántas tablas y cuántos trozos tiene cada una
for lado in (-1, 1):
    for t in range(TABLAS):
        v = []
        for i in range(TROZOS+1):
            a = i/TROZOS; v += [casco(a, t/TABLAS, lado, 0.06), casco(a, min(1, (t+1)/TABLAS+0.02), lado)]
        o = malla("Tabla", v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(TROZOS)], BLANCO if t == TABLAS-2 else ROJO, barco, True)
        g = o.modifiers.new("Grosor", "SOLIDIFY"); g.thickness = 0.06
popa = [casco(0, k/10, -1) for k in range(11)] + [casco(0, k/10, 1) for k in range(10, -1, -1)]
malla("Popa", popa, [tuple(range(len(popa)))], ROJO, barco)
for k in range(-5, 6):      # la cubierta, tablón a tablón
    x = k*0.29; largo = [i/40 for i in range(41) if 1.75*(1-max(0, (i/40-0.4)/0.6)**2.3)*0.85 > abs(x)+0.1]
    if len(largo) > 2: caja("Tablon", (x, 3.8-7.8*(largo[0]+largo[-1])/2, 0.75), (0.27, 7.8*(largo[-1]-largo[0]), 0.08), MADERA, barco)

def tubo(nombre, puntos, grosor, mat, padre=None):
    c = bpy.data.curves.new(nombre, "CURVE"); c.dimensions = "3D"; c.bevel_depth = grosor; s = c.splines.new("POLY"); s.points.add(len(puntos)-1)
    for q, p in zip(s.points, puntos): q.co = (*p, 1)
    c.materials.append(mat); o = bpy.data.objects.new(nombre, c); escena.collection.objects.link(o); o.parent = padre; return o
CUERDA = material("Cuerda", (0.45, 0.33, 0.16), 0.9)
VENTANA = material("Ventana", (1.0, 0.45, 0.10), 0.3)
for lado in (-1, 1): tubo("Borda", [casco(i/40, 1, lado) for i in range(41)], 0.09, MADERA, barco)
for x in (-0.9, 0.9):
    for y in (1.0, 2.8): caja("Poste", (x, y, 1.9), (0.16, 0.16, 2.3), MADERA, barco)
for k in range(7): caja("Pared", (-0.78+k*0.26, 1.0, 1.35), (0.24, 0.08, 1.2), BLANCO, barco)
caja("Cristal", (0, 1.02, 2.4), (1.6, 0.04, 0.85), VENTANA, barco)
caja("Techo", (0, 1.9, 3.1), (2.4, 2.5, 0.14), ROJO, barco)
cilindro("Mastil", (0, 2.0, 4.9), 0.08, 0.05, 3.6, MADERA, barco)
for p in ((-1.6, 0.6, 1.4), (1.6, 0.6, 1.4), (0, -3.9, 2.4)): tubo("Cabo", [(0, 2.0, 6.5), p], 0.02, CUERDA, barco)

FARO = Vector((-9, 26, 0)); LAMPARA = material("Lampara", (1.0, 0.8, 0.45), 0.3)
for k in range(6): cilindro("Torre", FARO+Vector((0, 0, 3.2+2*k)), 1.6-0.1*k, 1.5-0.1*k, 2, ROJO if k % 2 else BLANCO)
cilindro("Balcon", FARO+Vector((0, 0, 14.3)), 1.5, 1.5, 0.25, ROCA); cilindro("Foco", FARO+Vector((0, 0, 15.3)), 0.75, 0.75, 1.7, LAMPARA); cilindro("Tejado", FARO+Vector((0, 0, 16.7)), 1.15, 0.08, 1.1, ROJO)
for k in range(26):
    r = random.uniform(1.2, 3.2); p = FARO+Vector((random.uniform(-9, 7), random.uniform(-3, 4), random.uniform(-0.6, 0.9)))
    v = [(r*random.uniform(0.6, 1.1)*math.cos(a)*math.cos(e), r*random.uniform(0.6, 1.1)*math.sin(a)*math.cos(e), r*0.75*math.sin(e)) for e in (-0.6, 0.1, 0.7) for a in [2*math.pi*i/9 for i in range(9)]] + [(0, 0, r*0.8)]
    f = [(9*j+i, 9*j+(i+1) % 9, 9*j+9+(i+1) % 9, 9*j+9+i) for j in range(2) for i in range(9)] + [(18+i, 18+(i+1) % 9, 27) for i in range(9)]
    malla("Roca", v, f, ROCA).location = p

#@ 3 | Simulación oceánica FFT
bpy.data.objects.remove(bpy.data.objects["Mar"])
OLAS = 3.6                  # altura de las olas: súbelo para una tormenta peor
mar = malla("Mar", [(0, 0, 0)], [], AGUA); oceano = mar.modifiers.new("Oceano", "OCEAN")
oceano.geometry_mode = "GENERATE"; oceano.repeat_x = oceano.repeat_y = 4; oceano.spatial_size = 40
oceano.resolution = oceano.viewport_resolution = 14; oceano.wave_scale = OLAS; oceano.choppiness = 1.2
oceano.wind_velocity = 16; oceano.random_seed = 3; oceano.time = 3
bpy.context.view_layer.update()
def malla_del_mar():
    e = mar.evaluated_get(bpy.context.evaluated_depsgraph_get()); return e.data
xs = [v.co.x for v in malla_del_mar().vertices]; ys = [v.co.y for v in malla_del_mar().vertices]
mar.location = (-(min(xs)+max(xs))/2, -min(ys)-26, 0)
PICO = max(v.co.z for v in malla_del_mar().vertices)   # la ola más alta
def altura(x, y):           # a qué altura está el agua en un punto
    cerca = [v.co.z for v in malla_del_mar().vertices if abs(v.co.x+mar.location.x-x) < 0.6 and abs(v.co.y+mar.location.y-y) < 0.6]
    return sum(cerca)/max(1, len(cerca))
barco.location.z = altura(0, 0)+0.35; barco.rotation_euler = (-0.10, 0.09, -0.45)
camara.location.z = max(camara.location.z, altura(camara.location.x, camara.location.y)+2)

#@ 4 | Materiales PBR
def desgasta(mat, sucio, tam=1.4, cantidad=0.5, relieve=0.35):
    n, l = mat.node_tree.nodes, mat.node_tree.links; b = principal(mat)
    coord, ruido, rampa, rug, bump = [n.new(t) for t in ("ShaderNodeTexCoord", "ShaderNodeTexNoise", "ShaderNodeValToRGB", "ShaderNodeMapRange", "ShaderNodeBump")]
    ruido.inputs["Scale"].default_value = tam; ruido.inputs["Detail"].default_value = 10
    l.new(coord.outputs["Object"], ruido.inputs["Vector"]); l.new(ruido.outputs[0], rampa.inputs[0])
    e = rampa.color_ramp.elements; e[0].position, e[1].position = cantidad-0.12, cantidad+0.10     # más cantidad = más viejo
    e[0].color, e[1].color = (*sucio, 1), tuple(b.inputs["Base Color"].default_value); l.new(rampa.outputs[0], b.inputs["Base Color"])
    rug.inputs["To Min"].default_value, rug.inputs["To Max"].default_value = 0.75, 0.30
    l.new(ruido.outputs[0], rug.inputs["Value"]); l.new(rug.outputs[0], b.inputs["Roughness"])
    bump.inputs["Strength"].default_value = relieve; bump.inputs["Distance"].default_value = 0.05
    l.new(ruido.outputs[0], bump.inputs["Height"]); l.new(bump.outputs[0], b.inputs["Normal"])
desgasta(ROJO, (0.05, 0.015, 0.008)); desgasta(BLANCO, (0.16, 0.10, 0.05), 1.7, 0.47)
desgasta(MADERA, (0.03, 0.012, 0.005), 3); desgasta(ROCA, (0.012, 0.012, 0.014), 1.2, 0.5, 1.0)
b = principal(AGUA); b.inputs["Base Color"].default_value = (0.003, 0.022, 0.032, 1); b.inputs["Roughness"].default_value = 0.07; b.inputs["IOR"].default_value = 1.333
n, l = AGUA.node_tree.nodes, AGUA.node_tree.links
sitio, rizo, bump = n.new("ShaderNodeNewGeometry"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeBump")
rizo.inputs["Scale"].default_value = 1.6; rizo.inputs["Detail"].default_value = 9; bump.inputs["Strength"].default_value = 0.5; bump.inputs["Distance"].default_value = 0.15
l.new(sitio.outputs["Position"], rizo.inputs["Vector"]); l.new(rizo.outputs[0], bump.inputs["Height"]); l.new(bump.outputs[0], b.inputs["Normal"])

#@ 5 | Cielo procedural
n, l = mundo.node_tree.nodes, mundo.node_tree.links
coord, estira, nubes, rampa = [n.new(t) for t in ("ShaderNodeTexCoord", "ShaderNodeMapping", "ShaderNodeTexNoise", "ShaderNodeValToRGB")]
estira.inputs["Scale"].default_value = (1.5, 1.5, 3); nubes.inputs["Scale"].default_value = 2.3; nubes.inputs["Detail"].default_value = 11
e = rampa.color_ramp.elements; e[0].position, e[1].position = 0.36, 0.76     # junta los dos números = nubes más duras
e[0].color, e[1].color = (0.002, 0.005, 0.012, 1), (0.20, 0.34, 0.44, 1); m = e.new(0.54); m.color = (0.012, 0.035, 0.065, 1)
l.new(coord.outputs["Generated"], estira.inputs["Vector"]); l.new(estira.outputs[0], nubes.inputs["Vector"]); l.new(nubes.outputs[0], rampa.inputs[0]); l.new(rampa.outputs[0], fondo.inputs[0])
fondo.inputs[1].default_value = 0.7
sol.data.energy = 2.4; sol.data.color = (0.55, 0.75, 1.0)                     # el sol ahora es la luna, desde atrás
sol.rotation_euler = (Vector((0, 0, 0)) - Vector((9, 22, 15))).to_track_quat("-Z", "Y").to_euler()
def luz(tipo, lugar, fuerza, color, tam=1.0, mira=None, padre=None):
    d = bpy.data.lights.new("Luz", tipo); d.energy = fuerza; d.color = color
    if tipo == "AREA": d.size = tam
    else: d.shadow_soft_size = tam
    o = bpy.data.objects.new("Luz", d); escena.collection.objects.link(o); o.location = lugar; o.parent = padre
    if mira: o.rotation_euler = (Vector(mira) - Vector(lugar)).to_track_quat("-Z", "Y").to_euler()
    return o
suave = luz("AREA", (-6, -14, 7), 550, (0.55, 0.75, 1.0), 5, (0, 0, 2))
FAROL = material("Farol", (1.0, 0.45, 0.10), 0.3, brillo=30); cilindro("Farol", (0, 0.6, 2.75), 0.12, 0.12, 0.3, FAROL, barco)
luz("POINT", (0, 0.1, 2.7), 260, (1.0, 0.5, 0.18), 0.2, padre=barco)
principal(VENTANA).inputs["Emission Strength"].default_value = 4; principal(LAMPARA).inputs["Emission Strength"].default_value = 30
escena.view_settings.view_transform = "AgX"; escena.view_settings.look = "AgX - Medium High Contrast"; escena.view_settings.exposure = 0.6

#@ 6 | Dispersión subsuperficial
b = principal(AGUA); n, l = AGUA.node_tree.nodes, AGUA.node_tree.links
partes, cresta, color = n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeMapRange"), n.new("ShaderNodeValToRGB")
cresta.inputs["From Min"].default_value, cresta.inputs["From Max"].default_value = PICO*0.05, PICO*0.95     # solo la parte alta de la ola
l.new(sitio.outputs["Position"], partes.inputs[0]); l.new(partes.outputs["Z"], cresta.inputs["Value"]); l.new(cresta.outputs[0], color.inputs[0])
e = color.color_ramp.elements; e[0].color, e[1].color = (0.002, 0.015, 0.024, 1), (0.02, 0.36, 0.34, 1); l.new(color.outputs[0], b.inputs["Base Color"])
b.inputs["Subsurface Weight"].default_value = 0.4; b.inputs["Subsurface Radius"].default_value = (0.3, 1.2, 1.0); b.inputs["Subsurface Scale"].default_value = 0.6
brilla, potencia = n.new("ShaderNodeMath"), n.new("ShaderNodeMath"); potencia.operation = "POWER"; potencia.inputs[1].default_value = 2.5; brilla.operation = "MULTIPLY"
brilla.inputs[1].default_value = 0.35                                          # más = la ola se enciende más por dentro
l.new(cresta.outputs[0], potencia.inputs[0]); l.new(potencia.outputs[0], brilla.inputs[0]); l.new(brilla.outputs[0], b.inputs["Emission Strength"])
b.inputs["Emission Color"].default_value = (0.01, 0.6, 0.5, 1)

#@ 7 | Máscara de espuma
b = principal(AGUA); n, l = AGUA.node_tree.nodes, AGUA.node_tree.links
rompe, suma, corte, mezcla, seco = n.new("ShaderNodeTexNoise"), n.new("ShaderNodeMath"), n.new("ShaderNodeMapRange"), n.new("ShaderNodeMix"), n.new("ShaderNodeMapRange")
rompe.inputs["Scale"].default_value = 1.1; rompe.inputs["Detail"].default_value = 13; rompe.inputs["Roughness"].default_value = 0.72
l.new(sitio.outputs["Position"], rompe.inputs["Vector"])
suma.operation = "ADD"; l.new(cresta.outputs[0], suma.inputs[0]); l.new(rompe.outputs[0], suma.inputs[1])     # altura + ruido
corte.inputs["From Min"].default_value, corte.inputs["From Max"].default_value = 0.88, 1.02                   # baja los dos = más espuma
l.new(suma.outputs[0], corte.inputs["Value"])
mezcla.data_type = "RGBA"; mezcla.inputs["B"].default_value = (0.62, 0.72, 0.74, 1)
l.new(corte.outputs[0], mezcla.inputs["Factor"]); l.new(color.outputs[0], mezcla.inputs["A"]); l.new(mezcla.outputs["Result"], b.inputs["Base Color"])
seco.inputs["To Min"].default_value, seco.inputs["To Max"].default_value = 0.07, 0.8; l.new(corte.outputs[0], seco.inputs["Value"]); l.new(seco.outputs[0], b.inputs["Roughness"])

#@ 8 | Luz volumétrica
apunta = Vector((0.9, -0.55, 0.06)).normalized()                              # hacia dónde mira el faro
foco = luz("SPOT", FARO+Vector((0, 0, 15.3))+apunta*1.4, 5000000, (1.0, 0.75, 0.38), 0.4); foco.data.spot_size = math.radians(7); foco.data.spot_blend = 0.5
foco.rotation_euler = apunta.to_track_quat("-Z", "Y").to_euler()
AIRE = bpy.data.materials.new("Aire"); AIRE.use_nodes = True; n, l = AIRE.node_tree.nodes, AIRE.node_tree.links; n.remove(principal(AIRE))
humedo = n.new("ShaderNodeVolumeScatter"); humedo.inputs["Density"].default_value = 0.0015; humedo.inputs["Anisotropy"].default_value = 0.4     # más densidad = más niebla
l.new(humedo.outputs[0], next(x for x in n if x.type == "OUTPUT_MATERIAL").inputs["Volume"]); caja("Aire", (0, 50, 25), (260, 160, 80), AIRE)
for o in bpy.data.objects:                                                    # solo el faro ilumina la niebla
    if o.type == "LIGHT" and o != foco: o.visible_volume_scatter = False

#@ 9 | Sistema de partículas
GOTA = material("Gota", (0.6, 0.8, 0.95), 0.2, brillo=0.35); principal(GOTA).inputs["Alpha"].default_value = 0.4
v, f = [], []
for k in range(2600):                                                         # la lluvia: una sola malla
    y = -12+random.random()*50; x = random.uniform(-1, 1)*(4+0.45*(y+17)); z = random.uniform(0, 24); g = 0.006+0.0005*(y+13); a = random.uniform(0.4, 0.9); i = len(v)
    v += [(x-g, y, z), (x+g, y, z), (x+g-0.2*a, y, z-a), (x-g-0.2*a, y, z-a)]; f.append((i, i+1, i+2, i+3))
lluvia = malla("Lluvia", v, f, GOTA)
ESPUMA = material("Salpicadura", (0.8, 0.9, 0.95), 0.3); v, f = [], []
for k in range(2600):                                                         # el agua que levanta la proa
    lado = random.choice((-1, 1)); p = barco.matrix_basis @ Vector(casco(random.uniform(0.72, 1), 0.35, lado)); t = random.uniform(0.05, 0.75)
    d = Vector((lado*random.uniform(1, 4.5), random.uniform(-2.5, 1.5), random.uniform(1.5, 7)))*random.random()**0.4
    q = p+d*t+Vector((0, 0, -4.9*t*t)); r = random.choice((0.008, 0.012, 0.018, 0.028)); i = len(v)       # 4,9 = la mitad de la gravedad
    v += [q+Vector(c)*r for c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1.8), (0, 0, -1.8))]
    f += [(i+a, i+b_, i+c) for a, b_, c in ((0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5))]
salpicadura = malla("Salpicadura", v, f, ESPUMA)

#@ 10 | Profundidad de campo
camara.data.dof.use_dof = True
camara.data.dof.focus_distance = (camara.location - (barco.location+Vector((0, 0, 2)))).length      # enfoca el barco
camara.data.dof.aperture_fstop = 0.12                                         # más pequeño = fondo más borroso

#@ 11 | Cinemática inversa: el kraken
PIEL = material("Piel", (0.30, 0.025, 0.05), 0.3); desgasta(PIEL, (0.03, 0.006, 0.02), 1.3, 0.5, 0.6); principal(PIEL).inputs["Coat Weight"].default_value = 0.6
VENTOSA = material("Ventosa", (0.62, 0.30, 0.22), 0.35)
def brazo_ik(base, objetivo, largo, curva, trozos=28):
    # Cinemática inversa (FABRIK): tú dices dónde va la punta y las articulaciones se colocan solas
    base, objetivo, curva = Vector(base), Vector(objetivo), Vector(curva); paso = largo/(trozos-1)
    p = [base.lerp(objetivo, i/(trozos-1)) + curva*math.sin(math.pi*i/(trozos-1)) for i in range(trozos)]
    for vuelta in range(30):
        p[-1] = objetivo.copy()
        for i in range(trozos-2, -1, -1): p[i] = p[i+1] + (p[i]-p[i+1]).normalized()*paso
        p[0] = base.copy()
        for i in range(1, trozos): p[i] = p[i-1] + (p[i]-p[i-1]).normalized()*paso
    return p
def tentaculo(base, objetivo, largo, curva, grueso, cara, rizo=1.5):
    p = brazo_ik(base, objetivo, largo, curva); d = (p[-1]-p[-2]).normalized(); cara = Vector(cara); eje = d.cross(cara).normalized(); paso = largo/27*0.6
    from mathutils import Matrix
    for k in range(20): d = Matrix.Rotation(rizo*(0.10+0.02*k), 3, eje) @ d; p.append(p[-1]+d*paso); paso *= 0.955      # la punta se enrosca
    q = []
    for i in range(len(p)-1):                                                 # suaviza el camino
        a, b_, c, e = p[max(0, i-1)], p[i], p[i+1], p[min(len(p)-1, i+2)]
        for s in range(4): u = s/4; q.append(0.5*((2*b_)+(c-a)*u+(2*a-5*b_+4*c-e)*u*u+(3*b_-a-3*c+e)*u**3))
    N, L = len(q), 20; v, normal, lista = [], None, []
    for i in range(N):
        t = (q[min(N-1, i+1)]-q[max(0, i-1)]).normalized(); normal = cara if normal is None else normal; normal = (normal-t*normal.dot(t)).normalized(); lado = t.cross(normal); r = grueso*((1-i/N)**0.85*0.97+0.03)
        v += [q[i]+(normal*math.cos(2*math.pi*k/L)+lado*math.sin(2*math.pi*k/L))*r for k in range(L)]; lista.append((q[i], normal, lado, r))
    malla("Tentaculo", v, [(i*L+k, i*L+(k+1) % L, (i+1)*L+(k+1) % L, (i+1)*L+k) for i in range(N-1) for k in range(L)], PIEL, None, True)
    i = 5; vv, ff = [], []
    while i < N-3:                                                            # dos filas de ventosas
        c, nn, ll, r = lista[i]
        for s in (-1, 1):
            hacia = (nn*math.cos(0.42)+ll*math.sin(0.42)*s).normalized(); x = hacia.orthogonal().normalized(); y = hacia.cross(x); o = c+hacia*r*0.9
            for radio, sube in ((0.34, -0.05), (0.34, 0.10), (0.24, 0.13), (0.10, 0.02)):
                vv += [o+(x*math.cos(2*math.pi*k/14)+y*math.sin(2*math.pi*k/14))*radio*r+hacia*sube*r for k in range(14)]
            j = len(vv)-56; ff += [(j+14*m_+k, j+14*m_+(k+1) % 14, j+14*(m_+1)+(k+1) % 14, j+14*(m_+1)+k) for m_ in range(3) for k in range(14)] + [tuple(range(j+42, j+56))]
        largo_ = 0
        while i < N-3 and largo_ < r*0.75: largo_ += (q[i+1]-q[i]).length; i += 1
    malla("Ventosas", vv, ff, VENTOSA, None, True)

# base, objetivo, largo, curva, grosor, hacia dónde miran las ventosas. Cambia el objetivo: el brazo lo sigue
tentaculo((-6.5, 9, -2), (-4.6, 5.5, 10.5), 17, (-4, 0, 3), 0.95, (1, -0.5, 0))
tentaculo((9, 8, -2), (6.0, 3.5, 9.8), 16.5, (3, 0, 3), 1.0, (-1, -0.6, 0), -1.5)
tentaculo((-5.4, 1.0, -2), (-3.2, -1.2, 4.6), 10, (-3, 0, 2), 0.62, (1, -0.4, -0.2), 1.6)
tentaculo((6.6, -2.0, -2), (3.4, -2.4, 3.0), 8.5, (2.2, 0, 2), 0.55, (-1, -0.3, 0), -1.7)

CARA = Vector((2.3, 17, 7.2)); v, f = [], []; F, C = 60, 72                   # la cabeza: una esfera deformada
for j in range(F+1):
    for i in range(C):
        e, a = math.pi*(j/F-0.5), 2*math.pi*i/C; x, y, z = math.cos(e)*math.cos(a), math.cos(e)*math.sin(a), math.sin(e); h = 1+0.03*math.sin(z*14)*(z > 0.3)
        for s in (-1, 1): h += 0.16*math.exp(-((Vector((x, y, z))-Vector((s*0.52, -0.76, 0.38)).normalized()).length/0.2)**2)      # cejas enfadadas
        v.append(CARA+Vector((x*4.4*(1-0.28*max(0, z)**2)*h, y*4.2*h+max(0, z)**2*1.8, z*(7.6 if z > 0 else 9)*h)))
for j in range(F): f += [(j*C+i, j*C+(i+1) % C, (j+1)*C+(i+1) % C, (j+1)*C+i) for i in range(C)]
malla("Cabeza", v, f, PIEL, None, True)
OJO = material("Ojo", (1.0, 0.22, 0.01), 0.1, brillo=1.1); PUPILA = material("Pupila", (0, 0, 0), 0.1)
def bola(nombre, centro, radios, mat, mira):
    v = [(math.cos(math.pi*(j/16-0.5))*math.cos(2*math.pi*i/24), math.cos(math.pi*(j/16-0.5))*math.sin(2*math.pi*i/24), math.sin(math.pi*(j/16-0.5))) for j in range(17) for i in range(24)]
    o = malla(nombre, v, [(j*24+i, j*24+(i+1) % 24, (j+1)*24+(i+1) % 24, (j+1)*24+i) for j in range(16) for i in range(24)], mat, None, True)
    o.location = centro; o.scale = radios; o.rotation_euler = mira.to_track_quat("Z", "Y").to_euler(); return o
for s in (-1, 1):
    p = CARA+Vector((s*2.05, -2.95, 0.9)); mira = (camara.location-p).normalized()
    bola("Ojo", p, (0.95, 0.95, 0.95), OJO, mira); bola("Pupila", p+mira*0.75, (0.14, 0.62, 0.25), PUPILA, mira)
for lugar, fuerza, tono, tam in (((-6, 5, 15), 6000, (0.55, 0.8, 1.0), 5), ((13, 6, 6), 900, (1.0, 0.35, 0.12), 8)):
    luz("AREA", lugar, fuerza, tono, tam, CARA).visible_volume_scatter = False
camara.data.dof.aperture_fstop = 0.35

#@ 12 | Muévelo y sácalo
SEGUNDOS = 5; escena.render.fps = 30; escena.frame_start, escena.frame_end = 1, SEGUNDOS*30
def en_linea(datos):                                                          # velocidad constante
    from bpy_extras import anim_utils
    a = datos.animation_data
    for c in anim_utils.action_get_channelbag_for_slot(a.action, a.action_slot).fcurves:
        for k in c.keyframe_points: k.interpolation = "LINEAR"
oceano.time = 3; oceano.keyframe_insert("time", frame=1); oceano.time = 3+SEGUNDOS; oceano.keyframe_insert("time", frame=escena.frame_end); en_linea(mar)
copias = lluvia.modifiers.new("Copias", "ARRAY"); copias.use_relative_offset = False; copias.use_constant_offset = True; copias.constant_offset_displace = (5.4, 0, 24); copias.count = 2 + SEGUNDOS
lluvia.location = (0, 0, 0); lluvia.keyframe_insert("location", frame=1); lluvia.location = (-5.4*SEGUNDOS, 0, -24*SEGUNDOS); lluvia.keyframe_insert("location", frame=escena.frame_end); en_linea(lluvia)
giro = tuple(barco.rotation_euler)
for q in range(1, escena.frame_end+1, 5):                                     # el barco sube y baja con el agua (tarda un poco)
    escena.frame_set(q); t = q/30; barco.location.z = altura(0, 0)+0.35; barco.rotation_euler = (giro[0]+0.08*math.sin(t*1.6+1), giro[1]+0.06*math.sin(t*1.2), giro[2])
    barco.keyframe_insert("location", frame=q); barco.keyframe_insert("rotation_euler", frame=q)
salpicadura.hide_render = salpicadura.hide_viewport = True                    # son gotas quietas: solo para la foto

escena.render.engine = "CYCLES"; escena.cycles.samples = 48; escena.cycles.use_denoising = True
prefs = bpy.context.preferences.addons["cycles"].preferences                  # usa la tarjeta gráfica si la hay
for tipo in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
    try: prefs.compute_device_type = tipo; prefs.get_devices()
    except Exception: continue
    if any(d.type == tipo for d in prefs.devices):
        for d in prefs.devices: d.use = d.type == tipo
        escena.cycles.device = "GPU"; break
import os
escena.render.image_settings.media_type = "VIDEO"; escena.render.ffmpeg.format = "MPEG4"; escena.render.ffmpeg.codec = "H264"
escena.render.filepath = os.path.join(os.path.expanduser("~"), "mi_kraken.mp4")
escena.frame_set(1)
