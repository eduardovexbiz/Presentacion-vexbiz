import os
home = os.environ['HOME']
fpath = os.path.join(home, 'mnt', 'Presentacion-vexbiz', 'index.html')

f = open(fpath, 'r', encoding='utf-8')
html = f.read()
f.close()

# 1. Insert 3 new chapters BEFORE the epilogue
new_chapters = """
<!-- CAP 8: IMPORTADORES -->
<section class="scene" id="s-imp" style="--len:320vh" data-chapter="Capítulo 8|Importadores">
  <div class="pin">
    <div class="duo">
      <div>
        <p class="chap">CAPÍTULO 6 · IMPORTADORES</p>
        <h2>PRODUCTOS DEL MUNDO, <span class="gold">DIRECTO AL MERCADO VENEZOLANO</span>.</h2>
        <div class="steps">
          <div class="step on"><h3>PUBLICA TU CATÁLOGO IMPORTADO</h3><p>Sube tus productos con precio y existencias. Los compradores verificados te encuentran por categoría y compran directo al carrito.</p></div>
          <div class="step"><h3>EMPRESA VERIFICADA EN 72 HORAS</h3><p>Registra tu empresa, sube RIF y acta constitutiva. Vexbiz verifica y activa tu cuenta para vender.</p></div>
          <div class="step"><h3>CINCO NICHOS, CIENTOS DE CATEGORÍAS</h3><p>Industrial, Ferretería, Automotriz, Refrigeración y Telecomunicaciones. Tu catálogo llega a quien lo necesita.</p></div>
        </div>
        <div class="ticks" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
      </div>
    </div>
  </div>
</section>

<!-- CAP 9: FABRICANTES -->
<section class="scene" id="s-fab" style="--len:320vh" data-chapter="Capítulo 9|Fabricantes">
  <div class="pin">
    <div class="duo">
      <div>
        <p class="chap">CAPÍTULO 7 · FABRICANTES</p>
        <h2>FABRICADO AQUÍ, <span class="gold">VENDIDO POR VEXBIZ</span>.</h2>
        <div class="steps">
          <div class="step on"><h3>DEL FABRICANTE AL COMPRADOR</h3><p>Sin intermediarios. Publica tu línea de productos con marca, modelo y precio de fábrica. Los compradores agregan al carrito y tú despachas.</p></div>
          <div class="step"><h3>NACIONAL E INTERNACIONAL</h3><p>Dos tipos de cuenta para fabricantes de Venezuela y del exterior. La misma plataforma, el mismo mercado.</p></div>
          <div class="step"><h3>TU MARCA, VISIBLE PARA TODO EL PAÍS</h3><p>Perfil verificado con tu nombre comercial. Distribuidores, tiendas y mayoristas te encuentran.</p></div>
        </div>
        <div class="ticks" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
      </div>
    </div>
  </div>
</section>

<!-- CAP 10: INDUSTRIAL -->
<section class="scene" id="s-ind" style="--len:320vh" data-chapter="Capítulo 10|Industrial">
  <div class="pin">
    <div class="duo">
      <div>
        <p class="chap">CAPÍTULO 8 · INDUSTRIAL</p>
        <h2>UN MERCADO CERRADO PARA <span class="gold">EMPRESAS QUE CONFÍAN</span>.</h2>
        <div class="steps">
          <div class="step on"><h3>SOLO EMPRESAS VERIFICADAS</h3><p>Entrada restringida con aprobación. Cada empresa pide acceso y Vexbiz revisa sus documentos antes de aprobarla.</p></div>
          <div class="step"><h3>PRODUCTOS AL CARRITO, SERVICIOS POR SOLICITUD</h3><p>Los proveedores industriales venden con precio publicado. Los prestadores de servicios reciben solicitudes y acuerdan condiciones.</p></div>
          <div class="step"><h3>INVISIBLE PARA EL RESTO</h3><p>Solo los miembros del mercado Industrial ven sus productos y servicios. Los demás usuarios de Vexbiz no tienen acceso.</p></div>
        </div>
        <div class="ticks" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
      </div>
    </div>
  </div>
</section>

"""

# Insert before <!-- EPÍLOGO -->
if '<!-- EPÍLOGO -->' not in html:
    print("ERROR: Could not find epilogue marker")
    exit(1)
html = html.replace('<!-- EPÍLOGO -->', new_chapters + '<!-- EPÍLOGO -->')

# 2. Add JS render functions for the new scenes
generic_js = """
  /* ---------- new chapter scenes (importadores, fabricantes, industrial) ---------- */
  const impSteps=$$('#s-imp .step'),impTicks=$$('#s-imp .ticks span');
  function renderImp(p){const k=p<.33?0:p<.67?1:2;impSteps.forEach((s,i)=>s.classList.toggle('on',i===k));impTicks.forEach((s,i)=>s.classList.toggle('on',i===k));}
  const fabSteps=$$('#s-fab .step'),fabTicks=$$('#s-fab .ticks span');
  function renderFab(p){const k=p<.33?0:p<.67?1:2;fabSteps.forEach((s,i)=>s.classList.toggle('on',i===k));fabTicks.forEach((s,i)=>s.classList.toggle('on',i===k));}
  const indSteps=$$('#s-ind .step'),indTicks=$$('#s-ind .ticks span');
  function renderInd(p){const k=p<.33?0:p<.67?1:2;indSteps.forEach((s,i)=>s.classList.toggle('on',i===k));indTicks.forEach((s,i)=>s.classList.toggle('on',i===k));}
"""

marker = '  /* ---------- step-by-step scenes ---------- */'
if marker not in html:
    print("ERROR: Could not find step-by-step marker")
    exit(1)
html = html.replace(marker, generic_js + marker)

# 3. Add entries to the defs array
old_defs_end = "    {sel:'#s-pay',f:renderPay,stops:[.3,.635,.97],dur:1900,intro:true}\n  ];"
new_defs_end = """    {sel:'#s-pay',f:renderPay,stops:[.3,.635,.97],dur:1900,intro:true},
    {sel:'#s-imp',f:renderImp,stops:[.08,.63,1],dur:1500},
    {sel:'#s-fab',f:renderFab,stops:[.08,.63,1],dur:1500},
    {sel:'#s-ind',f:renderInd,stops:[.08,.63,1],dur:1500}
  ];"""
if old_defs_end not in html:
    print("ERROR: Could not find defs end")
    exit(1)
html = html.replace(old_defs_end, new_defs_end)

f = open(fpath, 'w', encoding='utf-8')
f.write(html)
f.close()

print("Done. Lines:", html.count('\n')+1, "Length:", len(html))
