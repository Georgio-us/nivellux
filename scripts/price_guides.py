"""Spanish price guides. Examples use published Valencia scenarios, never municipal tariffs."""
from html import escape
import re
from site_languages import SITE, HEADER_STYLE, header_phone, language_picker

BASE = '/es/precios/'
ARTICLE = '/es/blog/precios-reforma-valencia-2026/'
# slug, city, worked area, scope question and planning advice
CASES = {
    'piso-valencia': ('Valencia', 80, '¿Se puede abrir la cocina al salón en un piso de Ruzafa?',
        'Antes de contar con una cocina abierta, compruebe qué tipo de tabique separa las estancias y dónde pasan las bajantes. Pida dos opciones con el mismo mobiliario, una con la distribución actual y otra con la cocina abierta. Así verá cuánto cuesta realmente redistribuir.'),
    'piso-alicante': ('Alicante', 75, '¿Qué cambia si se mantienen los baños en su sitio?',
        'Para un piso en el centro de Alicante, marque en el plano los puntos de agua que se conservan. Compare renovar las tuberías por los recorridos actuales con trasladar el baño. En la segunda opción conviene valorar pendientes, altura del suelo y distancia a la bajante antes de elegir acabados.'),
    'piso-benidorm': ('Benidorm', 55, '¿Cómo se presupuesta una obra en una planta alta?',
        'En un apartamento en una torre de Benidorm, mida la cabina del ascensor y confirme las franjas de carga con la comunidad. Una encimera de una sola pieza puede requerir otro medio de elevación. Pida que el transporte vertical y la protección de zonas comunes figuren por separado.'),
    'piso-torrevieja': ('Torrevieja', 65, '¿Cómo calcular la obra de una segunda residencia?',
        'Si el apartamento está cerrado durante meses, revise las manchas junto a ventanas y terrazas antes de incluir solo pintura. Distinga una reparación localizada de una impermeabilización. Si vive fuera de Torrevieja, acuerde cuándo se revisarán las instalaciones antes de cerrar paredes.'),
    'piso-torrent': ('Torrent', 90, '¿Cuánto espacio se reforma si se conserva la cocina?',
        'En este piso de Torrent, si se deja intacta una cocina de 12 m², quedan 78 m² de intervención. El ahorro depende de qué partidas desaparecen. El cuadro eléctrico, la entrada de agua y los pasos de instalaciones pueden seguir dando servicio a toda la vivienda.'),
    'piso-paterna': ('Paterna', 95, '¿Qué ocurre si seguimos viviendo en el piso?',
        'Para organizar una reforma por fases en Paterna, identifique primero qué baño seguirá operativo y dónde se guardarán los muebles. Compare el coste de proteger y limpiar varias veces las mismas zonas con el de ejecutar toda la obra de una vez.'),
    'casa-valencia': ('Valencia', 140, '¿Qué hay que medir en una casa de El Cabanyal?',
        'En una casa de dos plantas, separe la superficie interior de la cubierta y el patio. Para comparar ofertas, indique si se conserva la escalera y si hay que reparar el forjado. Una intervención estructural necesita una valoración específica antes de cerrar el importe.'),
    'casa-alicante': ('Alicante', 160, '¿Incluyo el garaje y el porche en la superficie?',
        'Si la casa de Alicante tiene 160 m² interiores y un porche de 25 m², use 160 m² para el ejemplo. Para el porche indique si solo cambia el pavimento o también la cubierta. Presupueste el garaje según su uso y las instalaciones que necesite.'),
    'casa-benidorm': ('Benidorm', 180, '¿Cómo afecta el acceso a un chalet en pendiente?',
        'Si el acceso a la parcela en Benidorm se hace por escaleras, compruebe la distancia hasta la zona de descarga. Pida que se detallen el movimiento de materiales y la retirada de escombros. Separe los muros de contención y las terrazas del cálculo interior.'),
    'casa-torrevieja': ('Torrevieja', 110, '¿Qué conviene revisar en un bungalow con solárium?',
        'En un bungalow de Torrevieja, mida el solárium aparte. Si aparecen filtraciones en la planta inferior, valore primero los encuentros con los petos y los desagües. Pintar el techo interior sin resolver la entrada de agua puede obligar a repetir el trabajo.'),
    'casa-torrent': ('Torrent', 150, '¿Cómo comparar dos plantas con necesidades distintas?',
        'En un adosado de Torrent con 75 m² por planta, renovar la planta baja a 900 €/m² y actualizar la superior a 350 €/m² suma 93.750 €. Revise aparte la escalera y las instalaciones compartidas para evitar contarlas dos veces.'),
    'casa-paterna': ('Paterna', 200, '¿Qué partidas conviene separar en un chalet de La Cañada?',
        'Si se sustituyen ventanas y climatización, mida los huecos por estancia y defina qué zonas necesitan control independiente. Pida el coste del aislamiento por separado para comparar las alternativas antes de dimensionar los equipos.'),
    'villa-llave-en-mano': ('', 240, '¿Qué debe incluir la entrega llave en mano?',
        'Defina por escrito si la entrega incluye cocina equipada, armarios a medida, luminarias y puesta en marcha de la climatización. Para una villa de 240 m² con piscina y jardín, separe el interior, la envolvente y la parcela. No aplique la misma tarifa a las tres superficies.'),
    'reforma-estetica': ('', 60, '¿Cuándo deja de ser una reforma estética?',
        'Pintar, cambiar el pavimento y renovar puertas puede plantearse sin abrir rozas. Si hay que sustituir tuberías, rehacer el cuadro eléctrico o mover tabiques, pida partidas adicionales. Para pintar solo una habitación se mide la superficie de paredes y techos, no la del piso completo.'),
}
SPECIAL = {'villa-llave-en-mano': 'Reforma de villa llave en mano', 'reforma-estetica': 'Reforma estética por m²'}
RATES = [('Estética', 350, 'Pintura, suelos y carpintería interior sin modificar las instalaciones.'),
         ('Con instalaciones', 600, 'Renovación de electricidad y fontanería, cocina y baños sin una gran redistribución.'),
         ('Integral', 900, 'Redistribución, instalaciones y acabados. La estructura y las calidades pueden elevar el coste.')]
FAQ_LINK = '<a class="v4-text-link" href="/es/precios/">¿Cuánto cuesta reformar un piso o una casa?</a>'


def url(key):
    return BASE + key + '/' if key else BASE


def link(key, label):
    return f'<a href="{url(key)}">{label}</a>'


def price_nav():
    groups = []
    for kind, title in [('piso', 'Pisos'), ('casa', 'Casas')]:
        items = ''.join(
            f'<a href="{url(k)}" aria-label="{title} en {v[0]}">{v[0]}</a>'
            for k, v in CASES.items() if k.startswith(kind + '-')
        )
        groups.append(f'<div><strong>{title}</strong>{items}</div>')
    return f"""<nav class="nl-prices" aria-label="Precios de reformas">
    <div><strong>{link('', 'Precios de reformas')}</strong>{''.join(link(k, v) for k,v in SPECIAL.items())}</div>
    {''.join(groups)}</nav>"""


def money(n):
    return f'{n:,}'.replace(',', '.') + ' €'


def guide(key):
    city, area, question, advice = CASES[key]
    cosmetic = key == 'reforma-estetica'
    kind = 'un piso' if key.startswith('piso-') else 'una casa'
    subject = {'villa-llave-en-mano': 'reformar una villa llave en mano',
               'reforma-estetica': 'una reforma estética por m²'}.get(key, f'reformar {kind} en {city}')
    title = f'¿Cuánto cuesta {subject}?'
    rate = 350 if cosmetic else 900
    job = 'estética' if cosmetic else 'integral del interior'
    lead = f'Para {area} m², una reforma {job} a {rate} €/m² supone {money(area*rate)}.'
    rows = ''.join(f'<tr><th scope="row">{m} m²</th><td>{money(m*rate)}</td><td>{money(m*(500 if cosmetic else 1200))}</td></tr>'
                   for m in sorted({area, area-20, area+20, area+40}))
    compare = ''.join(f'<li><h3>{name}</h3><b>{money(area*r)}</b><p>{area} m² × {r} €/m²</p><p>{desc}</p></li>' for name,r,desc in RATES)
    related = {'piso-valencia':'ruzafa', 'casa-valencia':'el-cabanyal'}.get(key)
    project = f'<p><a href="/es/projects/{related}/">Ver proyecto en {"Ruzafa" if related=="ruzafa" else "El Cabanyal"}</a></p>' if related else ''
    body = f"""<section class="nl-detail-intro"><div><h1>{title}</h1><p>{lead} Es un ejemplo de cálculo para comparar opciones.</p>
    <a class="nl-detail-cta" href="/es/#estimate">Pedir presupuesto</a></div>
    <div class="price-table"><table><caption>Reforma {job} · ejemplos</caption>
    <thead><tr><th scope="col">Interior</th><th scope="col">{rate} €/m²</th><th scope="col">{500 if cosmetic else '1.200'} €/m²</th></tr></thead>
    <tbody>{rows}</tbody></table><p>Los importes ilustran dos presupuestos posibles. El coste final puede superar estos importes.</p></div></section>
    <section class="nl-detail-section"><h2>{question}</h2><p>{advice}</p>{project}</section>
    <section class="nl-detail-section"><h2>Tres opciones para {area} m²</h2><ul class="nl-detail-steps">{compare}</ul>
    <p>Usamos como ejemplo los importes de partida de la <a href="{ARTICLE}">guía de precios de Valencia</a>. No son tarifas locales ni una oferta cerrada. Los cálculos se limitan al interior. Solicite el desglose de materiales, impuestos, licencias y posibles trabajos exteriores.</p>
    <a class="nl-detail-cta" href="/es/#estimate">Pedir presupuesto</a></section>"""
    return title, lead + ' ' + question, body


def build_prices(root):
    from site_footer import footer, FOOTER_STYLE
    title = 'Precios de reformas por ciudad y tipo de vivienda'
    summary = 'Compare ejemplos de reforma integral a 900 €/m² y de reforma estética a 350 €/m². Usamos referencias de Valencia para ilustrar el cálculo, sin aplicar tarifas por municipio.'
    intro = f'<section class="nl-detail-intro"><div><h1>{title}</h1><p>{summary}</p></div></section>'
    for kind, label in [('piso-', 'Pisos'), ('casa-', 'Casas'), ('', 'Por tipo de obra')]:
        items = ''.join(f'<li><h3>{link(k, SPECIAL.get(k,city))}</h3><p>{area} m² · {money(area*(350 if k=="reforma-estetica" else 900))}</p><p>{q}</p></li>'
                        for k,(city,area,q,_) in CASES.items() if (k.startswith(kind) if kind else k in SPECIAL))
        intro += f'<section class="nl-detail-section"><h2>{label}</h2><ul class="nl-detail-steps">{items}</ul></section>'
    for key in ['', *CASES]:
        name, desc, content = guide(key) if key else (title,summary,intro)
        paths = {l: f'/{l}/' for l in ('ru','es','uk','en')}
        paths['es'] = url(key)
        target = root / url(key).strip('/')
        target.mkdir(parents=True,exist_ok=True)
        back = link('', 'Precios') if key else 'Precios'
        (target/'index.html').write_text(f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(name)} | NIVELLUX</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{SITE}{url(key)}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;display=swap">
<link rel="stylesheet" href="/site-warm.css?v=2"><link rel="stylesheet" href="/site-details.css?v=2">
<link rel="stylesheet" href="/price-guides.css">{HEADER_STYLE}{FOOTER_STYLE}
</head><body class="nl-detail-page">
<header class="nl-detail-header"><div class="nl-detail-wrap"><a class="nl-detail-logo" href="/es/">NIVEL<span>LUX</span></a>
<nav aria-label="Principal"><a href="/es/#services">Servicios</a><a href="/es/#portfolio">Proyectos</a><a href="/es/#contact">Contacto</a></nav>
<div class="nl-header-tools">{header_phone('es')}{language_picker(paths,'es')}</div></div></header>
<main class="nl-detail-wrap prices-main"><nav class="nl-crumbs" aria-label="Ruta"><ol><li><a href="/es/">Inicio</a></li><li>{back}</li></ol></nav>
{content}</main>{footer('es', paths)}</body></html>
""")
    sitemap = root/'sitemap.xml'
    xml = re.sub(r'^.*<loc>https://nivellux\.com/es/precios/.*\n', '', sitemap.read_text(), flags=re.M)
    entries = ''.join(f'  <url><loc>{SITE}{url(k)}</loc></url>\n' for k in ['', *CASES])
    sitemap.write_text(xml.replace('</urlset>',entries+'</urlset>'))
