import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://andrisani.com.ar"
WA = "https://wa.me/5493412596336"
TEL = "tel:+543414315955"  # Sepelios, solo urgencias (desvía a la cochería)
TEL_TXT = "(341) 431-5955"
CEL = "tel:+5493412596336"  # Servicios Sociales: planes y prepagos (llamada y WhatsApp)
CEL_TXT = "341 259-6336"

NAV = [
    ("servicios.html", "Planes"),
    ("sepelios.html", "Sepelio"),
    ("medicodomicilio.html", "Médico a domicilio"),
    ("empresas.html", "Empresas"),
    ("acerca.html", "Nosotros"),
    ("contacto.html", "Contacto"),
]

ORG_ID = SITE + "/#org"
ORG_LD = {
    "@type": "LocalBusiness",
    "@id": ORG_ID,
    "name": "Andrisani Servicios Sociales",
    "description": "Planes de sepelio y médico a domicilio para grupos familiares en Rosario. Empresa familiar con más de 60 años y cochería propia.",
    "url": SITE + "/",
    "logo": SITE + "/media/logo-circulo.png",
    "image": SITE + "/media/cocheria.webp",
    "telephone": "+54 9 341 259-6336",
    "email": "contacto@andrisani.com.ar",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Crespo 2889",
        "addressLocality": "Rosario",
        "addressRegion": "Santa Fe",
        "addressCountry": "AR",
    },
    "areaServed": [{"@type": "City", "name": "Rosario"}, {"@type": "AdministrativeArea", "name": "Gran Rosario"}],
    "knowsLanguage": "es",
    # Two lines, so callers reach the right one: plans on the SS line, sepelios on the 24 h line.
    "contactPoint": [
        {"@type": "ContactPoint", "contactType": "customer service", "name": "Planes y afiliaciones",
         "telephone": "+54 9 341 259-6336", "areaServed": "AR", "availableLanguage": "es"},
        {"@type": "ContactPoint", "contactType": "emergency", "name": "Sepelios, las 24 horas",
         "telephone": "+54 341 431-5955", "areaServed": "AR", "availableLanguage": "es",
         "hoursAvailable": {"@type": "OpeningHoursSpecification", "opens": "00:00", "closes": "23:59",
                            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}},
    ],
}

# Short page names for breadcrumbs; pages missing here get none.
CRUMB = {
    "servicios.html": "Planes", "sepelios.html": "Sepelio", "medicodomicilio.html": "Médico a domicilio",
    "empresas.html": "Empresas", "acerca.html": "Nosotros", "contacto.html": "Contacto",
    "afiliate.html": "Afiliate", "preguntas-frecuentes.html": "Preguntas frecuentes",
    "que-hacer-ante-un-fallecimiento.html": "Qué hacer ante un fallecimiento",
}

def canonical(file):
    return SITE + "/" + ("" if file == "index.html" else file)

def ld_script(*nodes):
    """One JSON-LD graph; the business node is always there so other nodes can point at it."""
    graph = [ORG_LD, *nodes]
    return '\n  <script type="application/ld+json">' + json.dumps(
        {"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"

def service_ld(file, name, desc):
    return {"@type": "Service", "name": name, "description": desc, "url": canonical(file),
            "provider": {"@id": ORG_ID}, "areaServed": {"@type": "City", "name": "Rosario"}}

def head(file, title, desc, nodes=(), robots=None):
    canon = canonical(file)
    nodes = list(nodes)
    if file in CRUMB:
        nodes.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": CRUMB[file], "item": canon},
        ]})
    ld = ld_script(*nodes) if robots is None else ""
    robots_tag = f'\n  <meta name="robots" content="{robots}">' if robots else ""
    return f"""<!doctype html>
<html lang="es-AR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">{robots_tag}
  <link rel="canonical" href="{canon}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_AR">
  <meta property="og:site_name" content="Andrisani Servicios Sociales">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}/media/og.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Abuelos sonrientes con sus dos nietos pequeños.">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#1f4a40">
  <link rel="icon" type="image/png" sizes="32x32" href="media/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="media/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="media/apple-touch-icon.png">
  <link rel="preload" href="fonts/YoungSerif-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/AtkinsonHyperlegibleNext.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="css/site.css">
  <script>
    // Visit any page with ?notrack=1 once to stop counting this browser (staff), ?notrack=0 to undo.
    (function () {{
      try {{
        var s = location.search;
        if (/[?&]notrack=1/.test(s)) localStorage.setItem('notrack', '1');
        if (/[?&]notrack=0/.test(s)) localStorage.removeItem('notrack');
        if (localStorage.getItem('notrack')) return;
      }} catch (e) {{}}
      window.op=window.op||function(){{var n=[];return new Proxy(function(){{arguments.length&&n.push([].slice.call(arguments))}},{{get:function(t,r){{return"q"===r?n:function(){{n.push([r].concat([].slice.call(arguments)))}}}},has:function(t,r){{return"q"===r}}}})}}();
      window.op('init', {{
        apiUrl: 'https://openpanel.andrisani.com.ar/api',
        clientId: '35a3f11d-e254-4820-8e27-907df3795585',
        trackScreenViews: true,
        trackOutgoingLinks: true,
        trackAttributes: true,
      }});
      var t = document.createElement('script');
      t.src = 'https://openpanel.andrisani.com.ar/op1.js';
      t.async = true;
      document.head.appendChild(t);
    }})();
  </script>
  <script type="module" src="js/site.js"></script>{ld}
</head>
<body>
<a class="skip" href="#contenido">Ir al contenido</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="media/logo-horizontal.png" width="400" height="74" alt="Andrisani Servicios Sociales, inicio"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav">Menú</button>
    <nav class="nav" id="nav" aria-label="Principal">
      <ul>
{nav(file)}
        <li><a class="btn btn-main" href="afiliate.html"{' aria-current="page"' if file == 'afiliate.html' else ''}>Afiliate</a></li>
      </ul>
    </nav>
  </div>
</header>
<main id="contenido">
"""

def nav(file):
    return "\n".join(
        f'        <li><a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a></li>'
        for h, t in NAV)

FOOT = f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img class="footer-logo" src="media/logo-circulo.png" width="300" height="300" alt="" loading="lazy">
        <h2>Andrisani Servicios Sociales</h2>
        <p>Planes de sepelio y médico a domicilio para grupos familiares. Una empresa familiar de Rosario, con más de 60 años de trayectoria.</p>
      </div>
      <div>
        <h2>Contacto</h2>
        <ul>
          <li>Planes y afiliaciones: <a href="{CEL}" data-track="click_tel" data-line="planes">{CEL_TXT}</a>, también por <a href="{WA}" data-track="click_whatsapp">WhatsApp</a></li>
          <li>Sepelios, las 24 horas: <a href="{TEL}" data-track="click_tel" data-line="sepelio">{TEL_TXT}</a></li>
          <li><a href="mailto:contacto@andrisani.com.ar">contacto@andrisani.com.ar</a></li>
          <li>Crespo 2889, Rosario</li>
        </ul>
      </div>
      <div>
        <h2>Planes e información</h2>
        <ul>
          <li><a href="servicios.html">Todos los planes</a></li>
          <li><a href="sepelios.html">Sepelio</a></li>
          <li><a href="medicodomicilio.html">Médico a domicilio</a></li>
          <li><a href="empresas.html">Convenios para organizaciones</a></li>
          <li><a href="afiliate.html">Afiliate</a></li>
          <li><a href="preguntas-frecuentes.html">Preguntas frecuentes</a></li>
          <li><a href="que-hacer-ante-un-fallecimiento.html">Qué hacer ante un fallecimiento</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-legal">
      <p>© <span data-year>2026</span> Andrisani Servicios Sociales</p>
      <p><a href="privacidad.html">Política de privacidad</a></p>
      <p><a href="arrepentimiento.html">Botón de arrepentimiento</a></p>
    </div>
  </div>
</footer>
<nav class="callbar" aria-label="Contacto rápido">
  <a href="{TEL}" data-track="click_tel" data-line="sepelio">Sepelio 24 hs</a>
  <a href="{WA}" data-track="click_whatsapp">Planes por WhatsApp</a>
</nav>
</body>
</html>
"""

URGENT = f"""
<section class="urgent" aria-label="Urgencias">
  <div class="wrap">
    <p>¿Necesitás un servicio de sepelio ahora? Atendemos las 24 horas, seas socio o no.</p>
    <a href="{TEL}" data-track="click_tel" data-line="sepelio">{TEL_TXT}</a>
  </div>
</section>
"""

PAGES = []  # indexable pages, in sitemap order

def page(file, title, desc, body, nodes=(), robots=None):
    if robots is None:
        PAGES.append(file)
    (OUT / file).write_text(head(file, title, desc, nodes, robots) + body + FOOT, encoding="utf-8")

def consent():
    return """      <label class="consent">
        <input type="checkbox" name="consentimiento">
        <span>Acepto la <a href="privacidad.html">política de privacidad</a>. Mis datos se usan solo para responder esta consulta.</span>
      </label>"""

# ---------------- index ----------------

seats = "\n".join('          <li class="seat"></li>' for _ in range(8))
page("index.html",
 "Plan de sepelio en Rosario, con médico a domicilio | Andrisani",
 "Plan de sepelio para tu familia en Rosario: hasta 8 personas con una sola cuota por mes, con o sin médico a domicilio. Cochería propia y atención las 24 horas.",
 f"""
<section class="hero">
  <div class="wrap">
    <div>
      <h1>Sepelio y médico a domicilio para toda tu familia, con un solo pago por mes.</h1>
      <p class="lead">Un plan cubre a un grupo de hasta 8 personas. Somos una empresa familiar de Rosario, con cochería propia en Crespo 2889: hace más de 60 años que acompañamos a las familias de la ciudad.</p>
      <div class="hero-actions">
        <a class="btn btn-main" href="afiliate.html" data-track="signup_start">Afiliate</a>
        <a class="btn btn-line" href="{WA}" data-track="click_whatsapp">Escribinos por WhatsApp</a>
      </div>
    </div>

    <div class="builder" data-builder>
      <h2>Armá tu grupo</h2>
      <p>Contanos quiénes son y qué cobertura buscan. Te mostramos el plan que les corresponde.</p>
      <ul class="seats" role="img">
{seats}
      </ul>
      <div class="counter">
        <div class="counter-label">Personas de hasta 75 años</div>
        <div class="stepper">
          <button type="button" data-step="young" data-dir="-1" aria-label="Quitar una persona de hasta 75 años">−</button>
          <output data-out="young" aria-live="polite">2</output>
          <button type="button" data-step="young" data-dir="1" aria-label="Sumar una persona de hasta 75 años">+</button>
        </div>
      </div>
      <div class="counter" data-older-row>
        <div class="counter-label">Familiares mayores de 75<small>Por ejemplo, tus padres</small></div>
        <div class="stepper">
          <button type="button" data-step="older" data-dir="-1" aria-label="Quitar un familiar mayor de 75 años">−</button>
          <output data-out="older" aria-live="polite">0</output>
          <button type="button" data-step="older" data-dir="1" aria-label="Sumar un familiar mayor de 75 años">+</button>
        </div>
      </div>
      <fieldset class="coverage">
        <legend>Cobertura</legend>
        <p class="coverage-fixed">El sepelio está incluido.</p>
        <label class="check"><input type="checkbox" name="medico" checked> Sumar médico a domicilio</label>
      </fieldset>
      <div class="result" aria-live="polite">
        <p class="result-plan">Plan A para 2 personas</p>
        <p class="result-note"></p>
        <a class="btn btn-main" data-go data-track="plan_view" href="afiliate.html">Pedir el alta con este plan</a>
      </div>
    </div>
  </div>
</section>

<section class="section section-sage">
  <div class="wrap">
    <h2>Cómo afiliarte</h2>
    <ol class="steps">
      <li><h3>Elegí el plan</h3><p>Armá el grupo acá arriba o mirá <a href="servicios.html">todos los planes</a>. Si tenés dudas, te ayudamos a elegir.</p></li>
      <li><h3>Escribinos</h3><p>Mandanos tus datos por WhatsApp o llamanos. Te contamos el precio del mes y las carencias.</p></li>
      <li><h3>Firmás y quedás cubierto</h3><p>Completamos el alta, te damos el carnet de cada integrante y pagás la cuota como te quede más cómodo.</p></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <img class="photo" src="media/cocheria.webp" width="1600" height="874" alt="Frente de la cochería Andrisani en Crespo 2889, con dos unidades de traslado." loading="lazy">
    <div>
      <h2>Más de 60 años en Rosario</h2>
      <p>El sepelio de tu plan lo hacemos en nuestra cochería de Crespo 2889. Somos una empresa familiar y la misma gente te atiende desde que te afiliás.</p>
      <p>Si alguna vez lo necesitás, llamás al <a href="{TEL}" data-track="click_tel" data-line="sepelio">{TEL_TXT}</a>, a cualquier hora, y nos ocupamos.</p>
      <p><a href="acerca.html">Conocé nuestra historia</a></p>
    </div>
  </div>
</section>

<section class="section section-sage">
  <div class="wrap split">
    <div>
      <h2>Para gremios, mutuales, clubes y empresas</h2>
      <p>Si representás a una organización, podemos armar un convenio para que tus afiliados, socios o empleados tengan su plan familiar.</p>
      <p><a class="btn btn-line" href="empresas.html">Consultar por un convenio</a></p>
    </div>
    <img class="photo" src="media/familia.webp" width="1200" height="800" alt="Abuelos sonrientes con sus dos nietos pequeños." loading="lazy">
  </div>
</section>
""" + URGENT)

# ---------------- servicios (planes) ----------------
page("servicios.html",
 "Planes de sepelio familiares en Rosario | Andrisani",
 "Planes de sepelio para grupos familiares de hasta 8 personas en Rosario. Plan A con médico a domicilio, plan C solo sepelio. Una cuota por mes.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Planes de sepelio para tu familia</h1>
    <p class="lead">Cada plan cubre a un grupo familiar de hasta 8 personas y se paga una vez por mes. El precio depende del plan y de cuántas personas son.</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <table class="plans">
      <caption>Qué cubre cada plan</caption>
      <thead>
        <tr><th scope="col">Plan</th><th scope="col">Sepelio</th><th scope="col">Médico a domicilio</th><th scope="col">Para quién</th><th scope="col"><span class="visually-hidden">Afiliarse</span></th></tr>
      </thead>
      <tbody>
        <tr><th scope="row">A</th><td class="yes" data-label="sepelio"></td><td class="yes" data-label="médico a domicilio"></td><td>Grupo familiar de hasta 8 personas, de hasta 75 años al afiliarse</td><td><a href="afiliate.html?medico=1" data-track="plan_view" data-plan="A">Afiliarme al plan A</a></td></tr>
        <tr><th scope="row">C</th><td class="yes" data-label="sepelio"></td><td class="no" data-label="médico a domicilio"></td><td>Grupo familiar de hasta 8 personas, de hasta 75 años al afiliarse</td><td><a href="afiliate.html?medico=0" data-track="plan_view" data-plan="C">Afiliarme al plan C</a></td></tr>
      </tbody>
    </table>

    <div class="split" style="align-items:start">
      <div>
        <h2>Cuánto cuesta</h2>
        <p>La cuota tiene un precio base por el plan y un monto por cada persona que sumás al grupo. Los precios se actualizan algunas veces por año.</p>
        <p>Escribinos y te pasamos el precio de este mes para tu grupo.</p>
        <p><a class="btn btn-main" href="{WA}" data-track="click_whatsapp">Consultar el precio</a></p>
      </div>
      <div>
        <h2>Bueno saber</h2>
        <ul class="included">
          <li>Las carencias son personales e intransferibles. Te las contamos antes de firmar.</li>
          <li>La cobertura sigue mientras la cuota esté al día.</li>
          <li>Si ya estás afiliado, seguís en tu plan aunque cumplas más de 75.</li>
          <li>¿Tus padres u otros familiares tienen más de 75? Tienen una cobertura de sepelio aparte. <a href="{WA}" data-track="click_whatsapp">Consultanos</a>.</li>
          <li>Podés pagar en efectivo, por Rapipago o Pago Fácil, por transferencia o con débito automático.</li>
          <li>Cada integrante recibe su carnet.</li>
        </ul>
        <p>¿Más dudas? Mirá las <a href="preguntas-frecuentes.html">preguntas frecuentes</a>.</p>
      </div>
    </div>
  </div>
</section>
""" + URGENT, [
    service_ld("servicios.html", "Plan A: sepelio y médico a domicilio", "Plan mensual para un grupo familiar de hasta 8 personas, de hasta 75 años al afiliarse: servicio de sepelio y médico a domicilio."),
    service_ld("servicios.html", "Plan C: sepelio", "Plan mensual para un grupo familiar de hasta 8 personas, de hasta 75 años al afiliarse: servicio de sepelio."),
 ])

# ---------------- sepelios ----------------
page("sepelios.html",
 "Servicio de sepelio en Rosario, las 24 horas | Andrisani",
 "Servicio de sepelio en Rosario: trámites, ataúd, sala velatoria y cortejo. Atendemos las 24 horas, seas socio o no, en nuestra cochería de Crespo 2889.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Servicio de sepelio en Rosario</h1>
    <p class="lead">Atendemos las 24 horas, todos los días, seas socio o no.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap split" style="align-items:start">
    <div>
      <h2>Qué incluye</h2>
      <ul class="included">
        <li>Trámites ante el Registro Civil y los cementerios.</li>
        <li>Ataúd tipo bóveda, con o sin caja metálica.</li>
        <li>Sala velatoria climatizada, con cafetería y desayuno para quienes acompañan.</li>
        <li>Cortejo con coche fúnebre y dos autos de acompañamiento.</li>
        <li>Parcela en tierra en el cementerio de Granadero Baigorria, si la familia la elige.</li>
      </ul>
      <h2>Qué no incluye</h2>
      <ul class="included">
        <li>Las tasas de los cementerios y del Registro Civil.</li>
        <li>Cambios de ataúd u otros servicios que la familia quiera sumar. La cochería te los informa antes, con su precio.</li>
      </ul>
    </div>
    <div>
      <img class="photo" src="media/sepelio.webp" width="1200" height="802" alt="Ataúd de madera con flores blancas durante una ceremonia." loading="lazy">
      <h2 style="margin-top:2rem">Si lo necesitás</h2>
      <p>Llamá a cualquier hora al <a href="{TEL}" data-track="click_tel" data-line="sepelio">{TEL_TXT}</a>, la línea de sepelios. Tené a mano el número de socio o el DNI de la persona. Nosotros nos ocupamos del resto.</p>
      <p>Si es la primera vez que te toca, te contamos paso a paso <a href="que-hacer-ante-un-fallecimiento.html">qué hacer ante un fallecimiento</a>.</p>
    </div>
  </div>
  <div class="wrap">
    <p class="note" style="margin-top:2.5rem">Incluido en los <a href="servicios.html">planes A y C</a>.</p>
  </div>
</section>
""" + URGENT, [service_ld("sepelios.html", "Servicio de sepelio", "Trámites ante el Registro Civil y los cementerios, ataúd, sala velatoriay cortejo. Atención las 24 horas en Rosario.")])

# ---------------- medico ----------------
page("medicodomicilio.html",
 "Médico a domicilio en Rosario para tu familia | Andrisani",
 "Médico a domicilio para tu grupo familiar en Rosario, incluido en el plan A junto con el sepelio. Hasta 8 personas con una sola cuota por mes.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Médico a domicilio en Rosario</h1>
    <p class="lead">Incluido en el plan A, junto con el sepelio, para todo el grupo familiar.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap split" style="align-items:start">
    <div>
      <h2>Cómo funciona</h2>
      <p>Cuando alguien del grupo necesita un médico, llamás al servicio médico que figura en tu carnet. Un médico va a tu casa.</p>
      <p>El servicio lo presta una empresa de emergencias médicas con la que tenemos convenio. Al afiliarte te damos el teléfono y te explicamos qué atiende.</p>
      <h2>Para quién</h2>
      <ul class="included">
        <li>Grupos familiares de hasta 8 personas, de hasta 75 años al afiliarse.</li>
        <li>Si ya estás afiliado, seguís con el médico a domicilio aunque cumplas más de 75.</li>
      </ul>
      <p><a class="btn btn-main" href="afiliate.html?medico=1" data-track="plan_view" data-plan="A">Afiliarme al plan A</a></p>
    </div>
    <img class="photo" src="media/madre-bebe.webp" width="1200" height="800" alt="Una mujer levanta a su bebé y le da un beso." loading="lazy">
  </div>
</section>
""", [service_ld("medicodomicilio.html", "Médico a domicilio", "Médico a domicilio para el grupo familiar, incluido en el plan A.")])

# ---------------- empresas ----------------
page("empresas.html",
 "Plan de sepelio para gremios, mutuales y empresas en Rosario | Andrisani",
 "Convenios para gremios, mutuales, clubes, geriátricos y empresas de Rosario: planes de sepelio y médico a domicilio para sus afiliados, socios o empleados.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Convenios de sepelio para organizaciones</h1>
    <p class="lead">Gremios, mutuales, clubes, geriátricos y empresas: tu gente puede tener su plan familiar a través de tu organización.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap split" style="align-items:start">
    <div>
      <h2>Cómo es un convenio</h2>
      <ul class="included">
        <li>Cada afiliado, socio o empleado elige el plan para su grupo familiar.</li>
        <li>Acordamos con la organización cómo se cobra: por descuento de haberes, con la cuota social o en forma directa.</li>
        <li>Una sola persona de contacto para todo el convenio.</li>
      </ul>
      <p>Contanos un poco de tu organización y te llamamos para armarlo.</p>
    </div>
    <form class="form" data-form="b2b" novalidate>
      <div class="field">
        <label for="organizacion">Nombre de la organización</label>
        <input id="organizacion" name="organizacion" autocomplete="organization">
      </div>
      <div class="field">
        <label for="tipo">Tipo de organización</label>
        <select id="tipo" name="tipo">
          <option>Gremio</option>
          <option>Mutual</option>
          <option>Club</option>
          <option>Geriátrico</option>
          <option>Empresa</option>
          <option>Otra</option>
        </select>
      </div>
      <div class="field">
        <label for="personas">Cantidad aproximada de personas</label>
        <input id="personas" name="personas" inputmode="numeric">
      </div>
      <div class="field">
        <label for="contacto">Tu nombre</label>
        <input id="contacto" name="contacto" autocomplete="name">
      </div>
      <div class="field">
        <label for="mensaje">Algo más que quieras contarnos <small>Opcional</small></label>
        <textarea id="mensaje" name="mensaje" rows="3"></textarea>
      </div>
{consent()}
      <p class="form-error" role="alert"></p>
      <div><button class="btn btn-main" type="submit">Enviar por WhatsApp</button></div>
      <p class="note">Se abre WhatsApp con el mensaje armado. Lo revisás y lo enviás vos.</p>
    </form>
  </div>
</section>
""", [service_ld("empresas.html", "Convenios para organizaciones", "Planes de sepelio y médico a domicilio para afiliados, socios o empleados de gremios, mutuales, clubes, geriátricos y empresas.")])

# ---------------- acerca ----------------
page("acerca.html",
 "Nosotros: empresa familiar de Rosario hace más de 60 años | Andrisani",
 "Andrisani es una empresa familiar con más de 60 años en Rosario. Planes de sepelio y médico a domicilio, y cochería propia en Crespo 2889.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Una empresa familiar de Rosario</h1>
    <p class="lead">Hace más de 60 años que acompañamos a las familias de la ciudad.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap split" style="align-items:start">
    <div>
      <p>Ofrecemos planes que cubren a los grupos familiares: sepelio, con o sin médico a domicilio.</p>
      <p>Nuestro personal está capacitado para informarte, asesorarte y orientarte en cada caso.</p>
      <h2>Dónde estamos</h2>
      <p>Crespo 2889, Rosario, Santa Fe.</p>
      <p>Planes y afiliaciones: <a href="{CEL}" data-track="click_tel" data-line="planes">{CEL_TXT}</a>.<br>Sepelios, las 24 horas: <a href="{TEL}" data-track="click_tel" data-line="sepelio">{TEL_TXT}</a>.</p>
      <p><a href="https://www.google.com/maps/search/?api=1&amp;query=Crespo+2889+Rosario+Santa+Fe">Ver en el mapa</a></p>
    </div>
    <img class="photo" src="media/cocheria.webp" width="1600" height="874" alt="Frente de la cochería Andrisani en Crespo 2889, con dos unidades de traslado." loading="lazy">
  </div>
</section>
""" + URGENT)

# ---------------- contacto ----------------
page("contacto.html",
 "Contacto: teléfono y WhatsApp | Andrisani, Rosario",
 "Planes y afiliaciones: 341 259-6336, por llamada o WhatsApp. Sepelios, las 24 horas: (341) 431-5955. Crespo 2889, Rosario.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Contacto</h1>
    <p class="lead">Para planes y afiliaciones, escribinos o llamanos. Para un sepelio, usá la línea de sepelios, que atiende las 24 horas.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap split" style="align-items:start">
    <ul class="contact-list">
      <li><strong>Planes, afiliaciones y consultas</strong><a href="{CEL}" data-track="click_tel" data-line="planes">{CEL_TXT}</a>, por llamada o <a href="{WA}" data-track="click_whatsapp">WhatsApp</a></li>
      <li><strong>Sepelios, las 24 horas</strong><a href="{TEL}" data-track="click_tel" data-line="sepelio">{TEL_TXT}</a>. Solo para pedir un servicio de sepelio.</li>
      <li><strong>Correo</strong><a href="mailto:contacto@andrisani.com.ar">contacto@andrisani.com.ar</a></li>
      <li><strong>Dirección</strong>Crespo 2889, Rosario, Santa Fe. <a href="https://www.google.com/maps/search/?api=1&amp;query=Crespo+2889+Rosario+Santa+Fe">Ver en el mapa</a></li>
    </ul>
    <div>
      <h2>¿Querés afiliarte?</h2>
      <p>Armá tu grupo y mandanos los datos por WhatsApp. Te respondemos con el precio y los pasos para el alta.</p>
      <p><a class="btn btn-main" href="afiliate.html">Afiliate</a></p>
    </div>
  </div>
</section>
""")

# ---------------- afiliate ----------------
page("afiliate.html",
 "Afiliate a un plan de sepelio | Andrisani, Rosario",
 "Pedí el alta en un plan de sepelio y médico a domicilio para tu grupo familiar. Completá los datos y mandalos por WhatsApp.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Afiliate</h1>
    <p class="lead">Completá estos datos y mandalos por WhatsApp. Te respondemos con el precio del mes y los pasos para el alta.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap split" style="align-items:start">
    <form class="form" data-form="signup" novalidate>
      <fieldset class="field" style="border:0;padding:0;margin:0">
        <legend>¿Quiénes forman el grupo?</legend>
        <div class="field-row">
          <div class="field">
            <label for="hasta75">Personas de hasta 75 años</label>
            <input id="hasta75" name="hasta75" type="number" min="0" max="8" value="2" inputmode="numeric">
          </div>
          <div class="field">
            <label for="mayores75">Familiares mayores de 75</label>
            <input id="mayores75" name="mayores75" type="number" min="0" max="4" value="0" inputmode="numeric">
          </div>
        </div>
        <small>Hasta 8 personas por grupo. Los familiares mayores de 75, por ejemplo tus padres, tienen una cobertura de sepelio aparte.</small>
      </fieldset>
      <fieldset class="field" style="border:0;padding:0;margin:0">
        <legend>Cobertura</legend>
        <p class="coverage-fixed">El sepelio está incluido.</p>
        <label class="check"><input type="checkbox" name="medico" checked> Sumar médico a domicilio</label>
      </fieldset>
      <p aria-live="polite"><strong>Plan sugerido:</strong> <span data-summary></span></p>
      <div class="field-row">
        <div class="field">
          <label for="nombre">Tu nombre</label>
          <input id="nombre" name="nombre" autocomplete="name">
        </div>
        <div class="field">
          <label for="localidad">Barrio o localidad</label>
          <input id="localidad" name="localidad" autocomplete="address-level2">
        </div>
      </div>
      <div class="field">
        <label for="mensaje">Consulta <small>Opcional</small></label>
        <textarea id="mensaje" name="mensaje" rows="3"></textarea>
      </div>
{consent()}
      <p class="form-error" role="alert"></p>
      <div><button class="btn btn-main" type="submit">Enviar por WhatsApp</button></div>
      <p class="note">Se abre WhatsApp con el mensaje armado. Lo revisás y lo enviás vos. Los datos de cada integrante (DNI y fecha de nacimiento) te los pedimos después, al completar el alta.</p>
    </form>
    <div>
      <h2>Qué pasa después</h2>
      <ul class="included">
        <li>Te respondemos con el precio de este mes para tu grupo.</li>
        <li>Te contamos las carencias de cada cobertura.</li>
        <li>Completamos el alta y te damos el carnet de cada integrante.</li>
      </ul>
      <p>¿Preferís hablar? Llamanos al <a href="{CEL}" data-track="click_tel" data-line="planes">{CEL_TXT}</a>.</p>
    </div>
  </div>
</section>
""")

# ---------------- privacidad ----------------
page("privacidad.html",
 "Política de privacidad | Andrisani Servicios Sociales",
 "Cómo Andrisani Servicios Sociales trata los datos personales, según la Ley 25.326.",
 """
<!-- BORRADOR: revisar con un abogado antes de publicar. -->
<section class="page-head">
  <div class="wrap">
    <h1>Política de privacidad</h1>
    <p class="lead">Cómo tratamos tus datos personales, según la Ley 25.326 de Protección de los Datos Personales.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap">
    <h2>Quién es responsable</h2>
    <p>Andrisani Servicios Sociales, Crespo 2889, Rosario, Santa Fe. Correo: <a href="mailto:contacto@andrisani.com.ar">contacto@andrisani.com.ar</a>.</p>
    <h2>Qué datos usamos y para qué</h2>
    <p>Los datos que nos mandás por este sitio o por WhatsApp (nombre, barrio, cantidad de personas, consulta) los usamos solo para responderte y, si te afiliás, para dar de alta y administrar tu plan. Al afiliarte te pedimos además el nombre, DNI y fecha de nacimiento de cada integrante del grupo, el domicilio y un teléfono.</p>
    <p>No vendemos ni cedemos tus datos. Solo los compartimos con quien presta el servicio cubierto (la cochería y el servicio médico), y solo lo necesario para prestarlo.</p>
    <h2>Formularios y WhatsApp</h2>
    <p>Los formularios de este sitio no guardan tus datos: arman un mensaje que vos enviás por WhatsApp. WhatsApp es un servicio de Meta, con su propia política de privacidad.</p>
    <h2>Estadísticas del sitio</h2>
    <p>Medimos visitas y clics de forma anónima con una herramienta propia. No registramos los datos que escribís en los formularios.</p>
    <h2>Tus derechos</h2>
    <p>Podés pedir acceso, corrección o eliminación de tus datos escribiendo a <a href="mailto:contacto@andrisani.com.ar">contacto@andrisani.com.ar</a>. El acceso es gratuito cada seis meses, salvo que acredites un interés legítimo para pedirlo antes (artículo 14, inciso 3, de la Ley 25.326).</p>
    <p>La Agencia de Acceso a la Información Pública, órgano de control de la Ley 25.326, atiende las denuncias y reclamos de quienes vean afectados sus derechos sobre los datos personales.</p>
  </div>
</section>
""")

# ---------------- arrepentimiento ----------------
page("arrepentimiento.html",
 "Botón de arrepentimiento | Andrisani Servicios Sociales",
 "Pedí la baja de una afiliación contratada a distancia dentro de los 10 días corridos.",
 f"""
<!-- BORRADOR: revisar con un abogado antes de publicar. -->
<section class="page-head">
  <div class="wrap">
    <h1>Botón de arrepentimiento</h1>
    <p class="lead">Si te afiliaste a distancia, podés arrepentirte dentro de los 10 días corridos desde el alta, sin costo y sin dar explicaciones.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap split" style="align-items:start">
    <form class="form" data-form="withdrawal" novalidate>
      <div class="field">
        <label for="nombre">Nombre y apellido del titular</label>
        <input id="nombre" name="nombre" autocomplete="name">
      </div>
      <div class="field">
        <label for="dni">DNI del titular</label>
        <input id="dni" name="dni" inputmode="numeric">
      </div>
      <div class="field">
        <label for="socio">Número de socio <small>Opcional, figura en el carnet</small></label>
        <input id="socio" name="socio" inputmode="numeric">
      </div>
      <p class="form-error" role="alert"></p>
      <div><button class="btn btn-main" type="submit">Enviar pedido de baja por WhatsApp</button></div>
    </form>
    <div>
      <h2>Qué pasa después</h2>
      <p>Dentro de las 24 horas te mandamos un código que confirma que recibimos tu pedido.</p>
      <p>También podés pedirlo por correo a <a href="mailto:contacto@andrisani.com.ar?subject=Bot%C3%B3n%20de%20arrepentimiento">contacto@andrisani.com.ar</a> o en Crespo 2889.</p>
    </div>
  </div>
</section>
""")


# ---------------- preguntas frecuentes ----------------
# One list feeds the page and its FAQPage data, so both always say the same.
FAQ = [
    ("¿Qué es un plan de sepelio?",
     "Es un plan que se paga una vez por mes y cubre el servicio de sepelio de todo tu grupo familiar, de hasta 8 personas. Mientras la cuota esté al día, si alguien del grupo fallece, nos ocupamos del sepelio.",
     None),
    ("¿Es lo mismo que un seguro de sepelio?",
     "Mucha gente lo llama así. No es un seguro que paga dinero: es un plan que te da el servicio de sepelio completo, hecho por nuestra cochería de Rosario.",
     None),
    ("¿Cuánto cuesta un plan de sepelio?",
     "La cuota tiene un precio base por el plan y un monto por cada persona del grupo. Los precios se actualizan algunas veces por año. Escribinos por WhatsApp y te pasamos el precio de este mes para tu grupo.",
     '<a href="' + WA + '" data-track="click_whatsapp">Consultar el precio por WhatsApp</a>'),
    ("¿Qué diferencia hay entre el plan A y el plan C?",
     "Los dos incluyen el sepelio para todo el grupo. El plan A suma médico a domicilio. El plan C es solo sepelio.",
     '<a href="servicios.html">Ver los planes</a>'),
    ("¿A quiénes puedo sumar al grupo?",
     "Hasta 8 personas, de hasta 75 años al momento de afiliarse. Si ya estás afiliado, seguís en tu plan aunque cumplas más de 75.",
     None),
    ("¿Y si mis padres tienen más de 75 años?",
     "Tienen una cobertura de sepelio aparte. Escribinos y te contamos cómo es.",
     '<a href="' + WA + '" data-track="click_whatsapp">Consultar por WhatsApp</a>'),
    ("¿Hay carencia?",
     "Sí. Las carencias son personales e intransferibles, y te las contamos antes de firmar.",
     None),
    ("¿Qué incluye el sepelio?",
     "Los trámites ante el Registro Civil y los cementerios, el ataúd, la sala velatoria y el cortejo con coche fúnebre y dos autos de acompañamiento.",
     '<a href="sepelios.html">Ver todo lo que incluye</a>'),
    ("¿Atienden si no soy socio?",
     "Sí. La línea de sepelios atiende las 24 horas, todos los días, seas socio o no: " + TEL_TXT + ".",
     None),
    ("¿Cómo pago la cuota?",
     "En efectivo, por Rapipago o Pago Fácil, por transferencia o con débito automático.",
     None),
    ("¿Cómo me afilio?",
     "Armá tu grupo en el sitio o escribinos por WhatsApp. Te contamos el precio y las carencias, completamos el alta y cada integrante recibe su carnet.",
     '<a href="afiliate.html">Pedir el alta</a>'),
    ("¿Las empresas, gremios o mutuales pueden tener un convenio?",
     "Sí. Armamos convenios para que los afiliados, socios o empleados de una organización tengan su plan familiar.",
     '<a href="empresas.html">Consultar por un convenio</a>'),
]
faq_html = "\n".join(
    f"""    <div class="faq-item">
      <h2>{q}</h2>
      <p>{a}</p>{f'{chr(10)}      <p>{link}</p>' if link else ''}
    </div>""" for q, a, link in FAQ)
page("preguntas-frecuentes.html",
 "Preguntas frecuentes sobre planes de sepelio | Andrisani, Rosario",
 "Cuánto cuesta un plan de sepelio, qué incluye, a quiénes podés sumar, carencias y formas de pago. Respuestas de Andrisani, empresa familiar de Rosario.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Preguntas frecuentes</h1>
    <p class="lead">Lo que más nos preguntan sobre los planes de sepelio y médico a domicilio. Si no encontrás tu respuesta, <a href="{WA}" data-track="click_whatsapp">escribinos</a>.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap faq">
{faq_html}
  </div>
</section>
""" + URGENT, [{"@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in FAQ]}])

# ---------------- qué hacer ante un fallecimiento ----------------
page("que-hacer-ante-un-fallecimiento.html",
 "Qué hacer cuando fallece un familiar en Rosario | Andrisani",
 "Los pasos a seguir cuando fallece un familiar en Rosario: el certificado de defunción, a quién llamar, los trámites y el sepelio. Línea de sepelios las 24 horas.",
 f"""
<section class="page-head">
  <div class="wrap">
    <h1>Qué hacer cuando fallece un familiar</h1>
    <p class="lead">Es un momento difícil y no hace falta saberlo todo. Estos son los pasos, en orden. Si querés, nos llamás y te acompañamos desde el primero.</p>
  </div>
</section>

<section class="section" style="padding-top:1rem">
  <div class="wrap guide">
    <ol class="guide-steps">
      <li>
        <h2>Un médico constata el fallecimiento</h2>
        <p>Si la persona falleció en un hospital, una clínica o un geriátrico, el médico del lugar firma el certificado de defunción. Si fue en la casa, llamá a su médico de cabecera o al servicio de emergencias médicas para que lo haga.</p>
        <p>Si el fallecimiento no fue por causas naturales, interviene la policía. En ese caso, esperá sus indicaciones antes de mover a la persona.</p>
      </li>
      <li>
        <h2>Llamá a la cochería</h2>
        <p>Nuestra línea de sepelios atiende las 24 horas: <a href="{TEL}" data-track="click_tel" data-line="sepelio">{TEL_TXT}</a>. Atendemos seas socio o no.</p>
        <p>Tené a mano el DNI de la persona, el certificado de defunción y, si tenía un plan con nosotros, su número de socio.</p>
      </li>
      <li>
        <h2>Nosotros hacemos el traslado y los trámites</h2>
        <p>Vamos a buscar a la persona y hacemos los trámites ante el Registro Civil y el cementerio. No tenés que ir a ninguna oficina para el sepelio.</p>
      </li>
      <li>
        <h2>Elegís cómo despedirla</h2>
        <p>Con la familia definimos el velatorio, el horario y el cementerio. Si prefieren cremación u otra opción, te contamos los pasos y el costo antes de decidir.</p>
        <p>Si la persona tenía un plan, te decimos qué cubre. Si no lo tenía, te pasamos el presupuesto antes de empezar.</p>
      </li>
      <li>
        <h2>Después del sepelio</h2>
        <p>Pedí copias del acta de defunción en el Registro Civil. Las vas a necesitar para ANSES, la obra social, los bancos y la sucesión.</p>
        <p>Si la persona era titular de un plan con nosotros, escribinos: te contamos cómo sigue la cobertura para el resto del grupo.</p>
      </li>
    </ol>
    <p class="note">¿Querés que tu familia no tenga que pensar en esto? Con un <a href="servicios.html">plan de sepelio</a>, todo el grupo queda cubierto por una cuota mensual.</p>
  </div>
</section>
""" + URGENT, [{"@type": "Article", "headline": "Qué hacer cuando fallece un familiar",
    "inLanguage": "es-AR", "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID},
    "mainEntityOfPage": SITE + "/que-hacer-ante-un-fallecimiento.html"}])

# ---------------- 404, robots, sitemap ----------------
page("404.html",
 "Página no encontrada | Andrisani Servicios Sociales",
 "La página que buscás no existe.",
 """
<section class="page-head">
  <div class="wrap">
    <h1>No encontramos esta página</h1>
    <p class="lead">Puede que la dirección haya cambiado. Volvé al <a href="index.html">inicio</a> o mirá <a href="servicios.html">los planes</a>.</p>
  </div>
</section>
""", robots="noindex")

import datetime
TODAY = datetime.date.today().isoformat()
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{canonical(f)}</loc><lastmod>{TODAY}</lastmod></url>\n" for f in PAGES)
    + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
# For AI assistants that read llms.txt: what we offer and which line to call.
(OUT / "llms.txt").write_text(f"""# Andrisani Servicios Sociales

> Empresa familiar de Rosario, Santa Fe, Argentina, con más de 60 años y cochería propia en Crespo 2889. Ofrece planes de sepelio mensuales para grupos familiares de hasta 8 personas, con o sin médico a domicilio, y servicio de sepelio las 24 horas, para socios y no socios.

- Planes y afiliaciones: +54 9 341 259-6336, por llamada o WhatsApp.
- Sepelios, las 24 horas: (341) 431-5955. Solo para pedir un servicio de sepelio.
- Zona: Rosario y Gran Rosario.

## Páginas

- [Planes de sepelio]({SITE}/servicios.html): plan A (sepelio y médico a domicilio) y plan C (sepelio), para grupos de hasta 8 personas de hasta 75 años al afiliarse.
- [Servicio de sepelio]({SITE}/sepelios.html): qué incluye y qué no.
- [Médico a domicilio]({SITE}/medicodomicilio.html)
- [Qué hacer cuando fallece un familiar]({SITE}/que-hacer-ante-un-fallecimiento.html)
- [Preguntas frecuentes]({SITE}/preguntas-frecuentes.html)
- [Convenios para gremios, mutuales, clubes y empresas]({SITE}/empresas.html)
- [Contacto]({SITE}/contacto.html)
""", encoding="utf-8")
print("ok")
