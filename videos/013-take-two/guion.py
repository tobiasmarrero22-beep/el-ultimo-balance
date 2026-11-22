# Vídeo 013 — Take-Two: la empresa que EA quiso comprar por 2.000 M$… y que hizo 3.790 M$ en un día con GTA 6 (guion del 22-nov-2026)
# Tema elegido por el usuario (22-nov) entre 4 opciones: actualidad, GTA 6 salió el 19-nov-2026.
#
# Hechos verificados (WebSearch, 22-nov-2026):
# - Ryan Brant funda Take-Two en Nueva York en 1993. En marzo de 1998 compra los activos de BMG Interactive (Bertelsmann), con los derechos de
#   Grand Theft Auto, por unos 9-14 M$ según la fuente. Rockstar Games nace en dic-1998 (Sam y Dan Houser, Terry Donovan, Jamie King, Gary
#   Foreman). DMA Design (Escocia), creadora de GTA, pasa a Take-Two en 1999 (hoy Rockstar North).
# - 2005, «Hot Coffee»: minijuego sexual oculto en San Andreas; la ESRB lo recalifica de M a AO (solo adultos), las grandes tiendas lo retiran;
#   Take-Two estima 24,5 M$ en devoluciones; acuerdo con la FTC sin multa; demanda colectiva cerrada en 2009 por 20,1 M$.
# - Feb-2007: Brant se declara culpable de falsificar registros (opciones sobre acciones con fechas cambiadas, 1997 y 2002); 5 años de libertad
#   condicional y unos 7,3 M$ (fiscal de Manhattan y SEC). 29-mar-2007: los accionistas (Oppenheimer, D. E. Shaw, S.A.C.) toman el consejo;
#   Strauss Zelnick, presidente del consejo (director general desde 2011).
# - Feb-2008: EA ofrece unos 2.000 M$ (26 $ y luego 25,74 $ por acción); Take-Two la rechaza («infravalora» la empresa) y pide esperar al
#   lanzamiento de GTA IV (abril de 2008: más de 500 M$ en su primera semana, Take-Two). EA retira la oferta el 14/15-sep-2008.
# - GTA V (2013): unos 800 M$ el primer día y 1.000 M$ en tres días; más de 230 M de copias distribuidas (Take-Two, ago-2026); la saga, casi 475 M.
#   Zynga: compra por 12.700 M$ (2022). Tráiler 1 de GTA 6 (dic-2023): 90 M de vistas en 24 h (Guinness).
# - GTA 6: de otoño de 2025 a 26-may-2026 y, el 6-nov-2025, al 19-nov-2026 (la acción cae un 7 % fuera de hora).
# - 19/20-nov-2026: Take-Two estima 3.790 M$ en ventas el primer día («el mayor lanzamiento del entretenimiento»; no aclara si incluye reservas);
#   Metacritic 99 (empata con Zelda: Ocarina of Time); críticas: 30 FPS, combate, arranque lento. PC: sin anuncio (GamesBeat: 1.er trim. 2027).
VOICE = "i4Kar2uamCWyas8TAu31"  # Adán
SPEED = 1.0

IMAGES = {
    "office_90s": "Photorealistic cinematic still, 1993, a young entrepreneur in his early twenties in a tiny cluttered New York office at night, boxy CRT computer, stacks of floppy disks and cardboard boxes, city lights through the window, documentary look, 16:9, no text, no logos",
    "game_shelf_2005": "Photorealistic cinematic still, 2005 video game store, a store employee removing game boxes from a shelf into a cardboard box, half-empty shelf, fluorescent lighting, documentary look, 16:9, no text, no logos, blank covers",
    "courthouse": "Photorealistic cinematic still, steps of a classical New York courthouse with tall stone columns, reporters with cameras waiting, overcast day, 2007, documentary look, 16:9, no text, no logos",
    "boardroom": "Photorealistic cinematic still, tense shareholder meeting in a corporate boardroom, investors in suits raising hands to vote, long table, New York skyline behind glass, 2007, documentary look, 16:9, no text, no logos",
    "offer_table": "Photorealistic cinematic still, two executives facing each other across a dark conference table, a thick contract pushed across the table, one leaning back refusing, dramatic side light, 16:9, no text, no logos",
    "launch_queue": "Photorealistic cinematic still, huge crowd of excited gamers lining up at midnight outside a video game store, neon pink and cyan lights, phones raised, rainy street reflections, 16:9, no text, no logos",
    "trading_up": "Photorealistic cinematic still, stock trading screens filled with green rising charts, a trader smiling in the background, modern trading floor, 16:9, no text, no logos",
}
# Imágenes IA ya hechas para 70x7 (mismo repositorio): se copian a img/ sin generar de nuevo
REUSE = {"controller": "70x7/003-guia/img/controller.png", "neon_city": "70x7/003-guia/img/neon_city.png",
         "highway_neon": "70x7/003-guia/img/highway_neon.png", "store_night": "70x7/003-guia/img/store_night.png",
         "friends_midnight": "70x7/003-guia/img/friends_midnight.png"}

def I(key, cap=None, pop=None, **kw):
    d = dict(type="img", key=key)
    if cap: d["cap"] = cap
    if pop: d["pop"] = pop
    d.update(kw); return d

def T(num, text):
    return dict(type="title", num=num, text=text.upper(), name=text)

SCENES = [
    # --- GANCHO ---
    dict(id="s01", text="En dos mil ocho, la mayor empresa de videojuegos de Estados Unidos ofreció unos dos mil millones de dólares por una compañía rival. La respuesta fue no.",
         visual=I("offer_table", pop=["2.000 M$… ¿NO?"])),
    dict(id="s02", text="Esta semana, esa misma compañía vendió casi el doble de eso en un solo día. Tres mil setecientos noventa millones de dólares en veinticuatro horas.",
         visual=dict(type="num", start=0, end=3790, suffix=" M$", label="VENTAS DE GTA 6 EN SU PRIMER DÍA (ESTIMACIÓN DE TAKE-TWO)")),
    dict(id="s03", text="La compañía se llama Take-Two. Y el juego, Grand Theft Auto seis.",
         visual=I("launch_queue", pop=["GTA 6"])),
    dict(id="s04", text="Pero antes de llegar hasta aquí, esta empresa sobrevivió a un escándalo que la sacó de las tiendas, a un fundador que terminó ante la justicia… y a un intento de compra hostil.",
         visual=dict(type="quote", text="UN ESCÁNDALO · UN JUICIO\nUNA COMPRA HOSTIL"),
         abre="P1: ¿Cómo sobrevivió Take-Two hasta el récord de GTA 6?"),

    # --- 01 UNA COMPRA DE SALDO ---
    dict(id="s05", text="Capítulo uno: una compra de saldo.", bloque="desarrollo", visual=T("01", "Una compra de saldo")),
    dict(id="s06", text="Nueva York, mil novecientos noventa y tres. Un joven de poco más de veinte años, Ryan Brant, funda una pequeña empresa de videojuegos. La llama Take-Two.",
         visual=I("office_90s", cap="NUEVA YORK, 1993")),
    dict(id="s07", text="Durante años, Take-Two es una empresa del montón: compra estudios pequeños y publica juegos que casi nadie recuerda.",
         visual=dict(type="year", year="1993", sub="NACE TAKE-TWO")),
    dict(id="s08", text="Hasta que en mil novecientos noventa y ocho hace la compra de su vida: la división de videojuegos de la discográfica alemana BMG.",
         visual=dict(type="versus", title="1998", left=["TAKE-TWO", "COMPRA"], right=["BMG INTERACTIVE", "VENDE"], mid="→", lcol="yellow", rcol="white")),
    dict(id="s09", text="En el paquete venían los derechos de un juego escocés bastante polémico, en el que hacías de ladrón de coches. Se llamaba Grand Theft Auto.",
         visual=I("highway_neon", pop=["GRAND THEFT AUTO"])),
    dict(id="s09b", text="Ese juego lo había creado DMA Design, un estudio de Dundee, en Escocia, el mismo de los Lemmings. En mil novecientos noventa y nueve, Take-Two también se quedó con el estudio. Hoy se llama Rockstar North.",
         visual=dict(type="quote", text="DMA DESIGN · DUNDEE\n→ ROCKSTAR NORTH")),
    dict(id="s10", text="Según las distintas fuentes, todo eso le costó entre nueve y catorce millones de dólares. Hoy, con GTA, Take-Two factura miles de millones al año.",
         visual=dict(type="num", start=0, end=14, prefix="≤ ", suffix=" M$", label="LO QUE PAGÓ POR BMG INTERACTIVE Y GTA (1998)")),
    dict(id="s11", text="Ese mismo año, unos hermanos británicos, Sam y Dan Houser, fundan en Nueva York el sello que se encargaría de GTA. Lo llaman **Rockstar Games**.",
         visual=dict(type="timeline", title="ROCKSTAR GAMES", points=[["1998", "Nace en Nueva York"], ["1999", "Se suma DMA Design, el estudio de GTA"], ["2001", "GTA III"]], hl=0)),
    dict(id="s12", text="En dos mil uno sale GTA tres, la primera ciudad en tres dimensiones de la saga. Es un fenómeno. Y con el éxito llegan los problemas.",
         visual=I("neon_city"), abre="P2: ¿Qué escándalo sacó a GTA de las tiendas?"),

    # --- 02 EL ESCÁNDALO ---
    dict(id="s13", text="Capítulo dos: el escándalo.", visual=T("02", "El escándalo")),
    dict(id="s14", text="Dos mil cinco. GTA San Andreas es uno de los juegos más vendidos del momento. Y unos aficionados encuentran algo escondido en su código.",
         visual=dict(type="year", year="2005", sub="GTA SAN ANDREAS")),
    dict(id="s15", text="Es un minijuego de contenido sexual que los creadores habían dejado bloqueado dentro del disco. En internet lo bautizan «**Hot Coffee**».",
         visual=dict(type="stamp", text="HOT COFFEE", stamp="2005", col="red")),
    dict(id="s16", text="El organismo que califica los juegos en Estados Unidos lo cambia a «solo para adultos». Y las grandes cadenas de tiendas lo retiran de sus estanterías.",
         visual=I("game_shelf_2005", pop=["RETIRADO DE LAS TIENDAS"]), cierra="P2"),
    dict(id="s17", text="Take-Two calcula el golpe de las devoluciones en veinticuatro millones y medio de dólares. Tiene que sacar una versión nueva del juego, sin ese contenido.",
         visual=dict(type="num", start=0, end=-24.5, dec=1, suffix=" M$", label="COSTE DE LAS DEVOLUCIONES (ESTIMACIÓN DE TAKE-TWO)")),
    dict(id="s18", text="Después llegarían una investigación del regulador de comercio de Estados Unidos y una demanda colectiva que se cerró por unos veinte millones.",
         visual=dict(type="headline", kicker="2006-2009", text="Take-Two cierra la demanda colectiva por «Hot Coffee»", mark="demanda", source="Paráfrasis de la prensa (GameSpot, 2009)")),
    dict(id="s19", text="Pero lo peor no estaba en los juegos. Estaba en las oficinas de la propia empresa.",
         visual=I("office_90s"), abre="P3: ¿Qué pasaba en las oficinas de Take-Two?"),

    # --- 03 EL JEFE ANTE LA JUSTICIA ---
    dict(id="s20", text="Capítulo tres: el jefe ante la justicia.", visual=T("03", "El jefe ante la justicia")),
    dict(id="s21", text="Los investigadores descubren que en Take-Two se cambiaban las fechas de las opciones sobre acciones, para que coincidieran con los días en que la acción estaba más barata.",
         visual=dict(type="lines", title="CÓMO FUNCIONABA EL TRUCO", x=["ENE", "FEB", "MAR", "ABR", "MAY"], series=[["ACCIÓN", [14, 11, 9, 12, 15], "yellow"]])),
    dict(id="s21b", text="Según la fiscalía de Manhattan, lo hizo al menos en mil novecientos noventa y siete y en dos mil dos.",
         visual=dict(type="timeline", title="SEGÚN LA FISCALÍA", points=[["1997", "Fechas cambiadas"], ["2002", "Otra vez"], ["2007", "Se declara culpable"]], hl=2)),
    dict(id="s22", text="Así, los directivos ganaban más dinero del que les correspondía. Y el que firmaba era el fundador, Ryan Brant.",
         visual=dict(type="quote", text="FECHAS CAMBIADAS\n= MÁS DINERO PARA LOS JEFES")),
    dict(id="s23", text="En febrero de dos mil siete, Brant se declara culpable de falsificar registros. Evita la cárcel, pero le caen cinco años de libertad condicional y unos siete millones de dólares entre multas y acuerdos.",
         visual=I("courthouse", cap="NUEVA YORK, 2007"), cierra="P3"),
    dict(id="s24", text="Un mes después, los grandes accionistas se hartan. En la junta de marzo de dos mil siete votan, echan al director general y toman el control del consejo.",
         visual=I("boardroom", pop=["REBELIÓN DE ACCIONISTAS"])),
    dict(id="s25", text="Al frente ponen a un ejecutivo de la televisión y el cine, **Strauss Zelnick**. Años después sería también su director general. Y todavía lo es.",
         visual=dict(type="timeline", title="STRAUSS ZELNICK", points=[["2007", "Presidente del consejo"], ["2011", "Director general"], ["2026", "El récord de GTA 6"]], hl=0)),
    dict(id="s26", text="Take-Two estaba tocada, con la acción por los suelos. Y en ese momento, un gigante vio la oportunidad perfecta para quedársela.",
         visual=I("offer_table"), abre="P4: ¿Quién quiso comprar Take-Two y qué pasó?"),

    # --- 04 LA OFERTA ---
    dict(id="s27", text="Capítulo cuatro: la oferta.", visual=T("04", "La oferta")),
    dict(id="s28", text="Febrero de dos mil ocho. Electronic Arts, la empresa de FIFA y de los Sims, ofrece unos dos mil millones de dólares por toda Take-Two.",
         visual=dict(type="num", start=0, end=2000, suffix=" M$", label="OFERTA DE ELECTRONIC ARTS (FEBRERO DE 2008)")),
    dict(id="s29", text="El consejo la rechaza en público: dice que la oferta infravalora la empresa. Electronic Arts no se rinde y va directamente a los accionistas.",
         visual=dict(type="stamp", text="RECHAZADA", stamp="2008", col="red")),
    dict(id="s29b", text="La oferta empezó en veintiséis dólares por acción. Después, Electronic Arts la bajó a veinticinco con setenta y cuatro, y Take-Two siguió diciendo que no.",
         visual=dict(type="num", start=26, end=25.74, dec=2, suffix=" $", label="PRECIO POR ACCIÓN QUE OFRECÍA ELECTRONIC ARTS")),
    dict(id="s30", text="Take-Two pide algo concreto: esperar al lanzamiento de su próximo juego antes de hablar de dinero. Ese juego era GTA cuatro.",
         visual=I("controller", pop=["ESPERAR A GTA IV"])),
    dict(id="s31", text="Sale en abril de dos mil ocho y vende más de quinientos millones de dólares en su primera semana. De repente, dos mil millones por toda la empresa ya no parecían tanto.",
         visual=dict(type="num", start=0, end=500, prefix="+", suffix=" M$", label="GTA IV EN SU PRIMERA SEMANA (TAKE-TWO)")),
    dict(id="s32", text="En septiembre, Electronic Arts retira la oferta. Take-Two sigue siendo independiente.",
         visual=dict(type="versus", title="SEPTIEMBRE DE 2008", left=["ELECTRONIC ARTS", "RETIRA LA OFERTA"], right=["TAKE-TWO", "INDEPENDIENTE"], mid="×", lcol="red", rcol="yellow"),
         cierra="P4"),
    dict(id="s33", text="Lo que vino después demostró que había rechazado la oferta más barata de la historia de los videojuegos.",
         visual=I("trading_up"), abre="P5: ¿Por qué esa oferta resultó tan barata?"),

    # --- 05 LA MÁQUINA DE DINERO ---
    dict(id="s34", text="Capítulo cinco: la máquina de dinero.", visual=T("05", "La máquina de dinero")),
    dict(id="s35", text="Dos mil trece. GTA cinco recauda unos ochocientos millones de dólares el primer día, y mil millones en tres. Ningún producto de entretenimiento había llegado tan rápido.",
         visual=dict(type="bars", title="VENTAS EN EL PRIMER DÍA (MILLONES DE DÓLARES)", data=[["GTA V (2013)", 800]], dec=0)),
    dict(id="s36", text="Y no paró. Más de doscientos treinta millones de copias. Con GTA Online, la gente lo siguió jugando, y pagando, durante más de una década.",
         visual=dict(type="num", start=0, end=230, prefix="+", suffix=" M", label="COPIAS DE GTA V (TAKE-TWO, AGOSTO DE 2026)")),
    dict(id="s36b", text="Y la saga entera ya va por casi cuatrocientos setenta y cinco millones de copias. Pocas marcas del entretenimiento han vendido tanto.",
         visual=dict(type="num", start=0, end=475, prefix="≈", suffix=" M", label="COPIAS DE TODA LA SAGA GTA (TAKE-TWO, 2026)")),
    dict(id="s37", text="Con esa caja, Take-Two salió de compras. En dos mil veintidós pagó doce mil setecientos millones de dólares por Zynga, la empresa de los juegos para celular.",
         visual=dict(type="num", start=0, end=12700, suffix=" M$", label="COMPRA DE ZYNGA (2022)"), cierra="P5"),
    dict(id="s38", text="Seis veces lo que Electronic Arts había ofrecido por toda Take-Two catorce años antes.",
         visual=dict(type="bars", title="MILES DE MILLONES DE DÓLARES", data=[["OFERTA DE EA (2008)", 2.0], ["COMPRA DE ZYNGA (2022)", 12.7]], dec=1)),
    dict(id="s39", text="Mientras tanto, todos esperaban el siguiente GTA. En diciembre de dos mil veintitrés, el primer tráiler de GTA seis llegó a noventa millones de vistas en veinticuatro horas.",
         visual=dict(type="num", start=0, end=90, suffix=" M", label="VISTAS DEL TRÁILER 1 EN 24 HORAS (GUINNESS)")),
    dict(id="s40", text="Pero el juego se retrasó. Primero a mayo de dos mil veintiséis. Y después, a noviembre. Ese día, la acción de Take-Two llegó a caer un siete por ciento.",
         visual=dict(type="timeline", title="LA FECHA DE GTA 6", points=[["2025", "Otoño (fecha original)"], ["MAY 2026", "Primer retraso"], ["19 NOV 2026", "Fecha final"]], hl=2)),
    dict(id="s41", text="La empresa se jugaba años de trabajo y miles de millones a una sola fecha. Y esa fecha llegó esta semana.",
         visual=I("store_night"), abre="P6: ¿Salió bien la apuesta de GTA 6?"),

    # --- 06 EL DÍA DEL RÉCORD ---
    dict(id="s42", text="Capítulo seis: el día del récord.", visual=T("06", "El día del récord")),
    dict(id="s43", text="Diecinueve de noviembre de dos mil veintiséis. GTA seis sale en PlayStation cinco y Xbox. Al día siguiente, Take-Two anuncia la cifra.",
         visual=I("launch_queue", cap="19 DE NOVIEMBRE DE 2026")),
    dict(id="s44", text="Tres mil setecientos noventa millones de dólares en el primer día. Según la empresa, el mayor lanzamiento de la historia del entretenimiento, por encima de cualquier película.",
         visual=dict(type="bars", title="VENTAS EN EL PRIMER DÍA (MILLONES DE DÓLARES)", data=[["GTA V (2013)", 800], ["GTA 6 (2026)", 3790]], dec=0)),
    dict(id="s45", text="Ojo con un detalle: es una estimación de la propia Take-Two, y no aclara si incluye el dinero de las reservas. Aun así, es casi cinco veces lo que hizo GTA cinco.",
         visual=dict(type="quote", text="ESTIMACIÓN DE TAKE-TWO\n¿INCLUYE LAS RESERVAS?")),
    dict(id="s45b", text="La consultora Sensor Tower hizo su propio cálculo: unos veinticuatro millones y medio de copias vendidas.",
         visual=dict(type="num", start=0, end=24.5, dec=1, suffix=" M", label="COPIAS DE GTA 6 (ESTIMACIÓN DE SENSOR TOWER)")),
    dict(id="s46", text="Y la crítica acompaña: noventa y nueve sobre cien en Metacritic, la misma nota que The Legend of Zelda: Ocarina of Time, el récord histórico.",
         visual=dict(type="num", start=0, end=99, label="NOTA EN METACRITIC (EMPATA EL RÉCORD HISTÓRICO)")),
    dict(id="s47", text="No todo son elogios: muchos críticos se quejan de que va a treinta imágenes por segundo, de un combate algo torpe y de un arranque lento. Pero las ventas no se resienten.",
         visual=dict(type="quote", text="30 FPS · COMBATE TORPE\nARRANQUE LENTO"), cierra="P6"),
    dict(id="s48", text="¿Y en PC? Todavía no hay anuncio oficial. Un informe de GamesBeat habla de principios de dos mil veintisiete. Así que esta historia todavía no terminó.",
         visual=I("friends_midnight", pop=["¿Y EN PC?"])),

    # --- CIERRE ---
    dict(id="s49", text="Así que la próxima vez que veas el logo de Take-Two, acuérdate: es la empresa que compró GTA por menos de quince millones, sobrevivió a un escándalo y a su propio fundador, y rechazó dos mil millones.", bloque="cierre", cierra="P1",
         visual=dict(type="quote", text="≤ 15 M$ → 3.790 M$\nEN UN DÍA")),
    dict(id="s50", text="Y que esta semana, con un solo juego, hizo casi el doble de esa oferta en veinticuatro horas.",
         visual=dict(type="bars", title="MILES DE MILLONES DE DÓLARES", data=[["OFERTA DE EA (2008)", 2.0], ["GTA 6, PRIMER DÍA", 3.79]], dec=2)),
    dict(id="s51", text="¿Tú ya lo estás jugando, o esperas a la versión de PC? Cuéntamelo en los comentarios.",
         visual=I("controller")),
    dict(id="s52", text="Y si te gustan estas historias de empresas que suben y caen, suscríbete: cada semana, un nuevo balance.",
         visual=I("neon_city")),
]

FALLBACK = {
    "s01": dict(type="num", start=0, end=2000, suffix=" M$", label="LA OFERTA QUE RECHAZARON (2008)"),
    "s03": dict(type="quote", text="TAKE-TWO\nGRAND THEFT AUTO VI"),
    "s06": dict(type="year", year="1993", sub="RYAN BRANT FUNDA TAKE-TWO EN NUEVA YORK"),
    "s16": dict(type="stamp", text="SOLO ADULTOS", stamp="RETIRADO", col="red"),
    "s19": dict(type="quote", text="LO PEOR ESTABA\nEN LAS OFICINAS"),
    "s23": dict(type="stamp", text="CULPABLE", stamp="2007", col="red"),
    "s24": dict(type="stamp", text="REBELIÓN DE ACCIONISTAS", stamp="MARZO 2007", col="yellow"),
    "s26": dict(type="quote", text="UN GIGANTE\nVIO LA OPORTUNIDAD"),
    "s33": dict(type="quote", text="¿LA OFERTA MÁS BARATA\nDE LA HISTORIA?"),
    "s43": dict(type="year", year="2026", sub="19 DE NOVIEMBRE: SALE GTA 6"),
}

PRONUNCIA = {"Take-Two": "Teik Tu", "Ryan Brant": "Ráian Brant", "BMG": "be eme ye", "Grand Theft Auto": "Grand Zeft Óto",
             "Rockstar Games": "Rókstar Guéims", "Rockstar": "Rókstar", "Houser": "Jáuser", "San Andreas": "San Andreas",
             "Hot Coffee": "Jot Cófi", "Strauss Zelnick": "Straus Sélnik", "Electronic Arts": "Electrónic Arts", "Sims": "Sims",
             "GTA": "ye te a", "Zynga": "Sínga", "PlayStation": "Pléisteishon", "Xbox": "Ékisbox", "Metacritic": "Metacrític",
             "The Legend of Zelda: Ocarina of Time": "Ze Léyend of Selda, Ocarina of Taim", "GamesBeat": "Guéims Bit", "Sensor Tower": "Sénsor Táuer", "DMA Design": "de eme a Disáin", "Dundee": "Dandí", "Lemmings": "Lémings", "Rockstar North": "Rókstar Norz", "GTA Online": "ye te a Online"}

# Shorts (pautas del 15-nov): cifra o conflicto en el primer segundo, 20–25 s, bucle y cierre hacia el largo.
SHORTS = {
    "a": {"bar": "LA OFERTA RECHAZADA", "scenes": [
        dict(id="a01", text="Dos mil millones de dólares. Eso le ofreció Electronic Arts a Take-Two en dos mil ocho. Le dijeron que no.", key="offer_table"),
        dict(id="a02", text="Esta semana, Take-Two vendió casi el doble en un solo día con GTA seis: tres mil setecientos noventa millones.", key="launch_queue"),
        dict(id="a03", text="La empresa que rechazó dos mil millones acaba de hacer el lanzamiento más grande del entretenimiento.", key="trading_up"),
        dict(id="a04", text="La historia completa, en el vídeo del canal.", key="neon_city"),
    ]},
    "b": {"bar": "GTA POR MENOS DE 15 M$", "scenes": [
        dict(id="b01", text="En mil novecientos noventa y ocho, Take-Two compró los derechos de GTA por menos de quince millones de dólares.", key="office_90s"),
        dict(id="b02", text="Venían en un paquete con la división de videojuegos de una discográfica alemana.", key="highway_neon"),
        dict(id="b03", text="Esta semana, GTA seis vendió tres mil setecientos noventa millones en su primer día.", key="launch_queue"),
        dict(id="b04", text="La historia completa, en el vídeo del canal.", key="controller"),
    ]},
}
FALLBACK.update({
    "a01": dict(type="num", start=0, end=2000, suffix=" M$", label="OFERTA DE EA (2008)"), "a02": dict(type="num", start=0, end=3790, suffix=" M$", label="GTA 6, PRIMER DÍA"),
    "a03": dict(type="quote", text="RECHAZÓ 2.000 M$\nHIZO 3.790 M$ EN UN DÍA"), "a04": dict(type="quote", text="LA HISTORIA COMPLETA\nEN EL CANAL 👆"),
    "b01": dict(type="num", start=0, end=15, prefix="≤ ", suffix=" M$", label="LO QUE PAGÓ POR GTA (1998)"), "b02": dict(type="quote", text="BMG INTERACTIVE\n→ TAKE-TWO"),
    "b03": dict(type="num", start=0, end=3790, suffix=" M$", label="GTA 6, PRIMER DÍA"), "b04": dict(type="quote", text="LA HISTORIA COMPLETA\nEN EL CANAL 👆"),
})

THUMBS = [
    dict(img="offer_table", zoom=1.25, cx=0.72, shade=["left", 230, 0.6], items=[
        ["text", 45, 50, "2.000 M$", 190, "white", "la"], ["stamp", "RECHAZADO", 330, 470, -10, 110]]),
    dict(img="launch_queue", zoom=1.05, cx=0.6, shade=["left", 230, 0.6], items=[
        ["text", 45, 60, "3.790 M$", 200, "yellow", "la"], ["text", 45, 310, "EN 1 DÍA", 170, "white", "la"], ["badge", 45, 540, 400, 660, "GTA 6", 100]]),
    dict(img="offer_table", zoom=1.25, cx=0.72, shade=["left", 230, 0.6], items=[
        ["text", 45, 60, "DIJERON", 170, "white", "la"], ["text", 45, 270, "QUE NO", 190, "red", "la"], ["badge", 45, 520, 500, 640, "2.000 M$", 100]]),
    dict(img="launch_queue", zoom=1.05, cx=0.6, shade=["left", 220, 0.55], items=[
        ["text", 45, 60, "GTA 6", 230, "yellow", "la"], ["badge", 45, 380, 560, 510, "3.790 M$", 110]]),
    dict(img="trading_up", zoom=1.05, cx=0.6, shade=["left", 230, 0.6], items=[
        ["text", 45, 60, "2.000 M$", 150, "red", "la"], ["text", 45, 250, "→ 3.790 M$", 150, "yellow", "la"], ["text", 45, 440, "EN UN DÍA", 120, "white", "la"]]),
    dict(img="courthouse", zoom=1.1, cx=0.6, shade=["left", 220, 0.6], items=[
        ["text", 45, 60, "EL JEFE", 180, "white", "la"], ["text", 45, 290, "CULPABLE", 170, "red", "la"]]),
    dict(img="game_shelf_2005", zoom=1.1, cx=0.7, shade=["left", 230, 0.6], items=[
        ["text", 45, 60, "RETIRADO", 170, "red", "la"], ["text", 45, 280, "DE LAS", 140, "white", "la"], ["text", 45, 450, "TIENDAS", 160, "white", "la"]]),
    dict(img="neon_city", zoom=1.05, cx=0.6, shade=["left", 220, 0.6], items=[
        ["text", 45, 60, "RÉCORD", 200, "yellow", "la"], ["text", 45, 320, "HISTÓRICO", 150, "white", "la"], ["badge", 45, 540, 400, 660, "GTA 6", 100]]),
    dict(img="office_90s", zoom=1.1, cx=0.7, shade=["left", 230, 0.6], items=[
        ["text", 45, 60, "GTA POR", 170, "white", "la"], ["text", 45, 280, "< 15 M$", 200, "yellow", "la"]]),
    dict(img="offer_table", zoom=1.25, cx=0.72, shade=["left", 200, 0.55], items=[
        ["stamp", "RECHAZADO", 420, 250, -10, 120], ["badge", 45, 470, 520, 600, "2.000 M$", 100]]),
]
THUMBS_TOP = [2, 1, 5]

META = {
    "code": "013",
    "name": "Take-Two",
    "intro_chapter": "La oferta que rechazaron",
    "titles": [
        "Rechazaron 2.000 millones… y esta semana hicieron el doble en un día",
        "Take-Two: la empresa que casi pierde GTA (y hoy rompe todos los récords)",
        "La compra hostil que fracasó… y el récord de GTA 6",
    ],
    "description": "En 2008, Electronic Arts ofreció unos 2.000 millones de dólares por Take-Two. La respuesta fue no. Esta semana, con GTA 6, Take-Two estima que vendió 3.790 millones en un solo día. Cómo una empresa que compró GTA casi de saldo sobrevivió al escándalo de «Hot Coffee», a su fundador ante la justicia y a una compra hostil, hasta el lanzamiento más grande del entretenimiento.",
    "sources": [
        "Take-Two Interactive: compra de BMG Interactive (1998) y nacimiento de Rockstar Games; resultados de GTA IV (2008) y GTA V (2013, 2026)",
        "ESRB, FTC y GameSpot (2005-2009): «Hot Coffee», recalificación a «solo adultos», devoluciones (24,5 M$) y demanda colectiva (20,1 M$)",
        "NBC News, Engadget y CFO.com (2007): Ryan Brant se declara culpable de falsificar registros (opciones con fechas cambiadas)",
        "CNBC y NBC News (marzo de 2007): los accionistas toman el control del consejo de Take-Two; Strauss Zelnick, presidente",
        "Fortune, Game Developer y Tom's Hardware (2008): oferta de Electronic Arts (~2.000 M$), rechazo y retirada",
        "Take-Two (2022): compra de Zynga por 12.700 M$; Guinness World Records: GTA V y el tráiler 1 de GTA 6",
        "Variety y PC Gamer (noviembre de 2025): retraso de GTA 6 al 19 de noviembre de 2026",
        "CNBC, Forbes y CNN (20 de noviembre de 2026): 3.790 M$ el primer día según Take-Two; Sensor Tower: 24,5 M de copias; Metacritic (99); GamesBeat: versión para PC",
    ],
    "disclosure": "Las imágenes son ilustraciones generadas con IA: no muestran personas, lugares ni escenas reales, ni imágenes del juego. Narración con voz sintética. Canal no afiliado a Take-Two ni a Rockstar Games.",
    "altered": "Sí",
    "hashtags": "#GTA6 #TakeTwo #Negocios",
    "tags": ["take two", "gta 6", "gta 6 récord", "gta 6 ventas", "rockstar games", "electronic arts", "hot coffee", "gta v",
             "historia de empresas", "auge y caída", "negocios", "videojuegos", "el último balance"],
    "pinned": "¿Ya estás jugando GTA 6, o esperas la versión de PC? 🎮 Cuéntamelo 👇",
    "playlist": "Auges y caídas",
    "category": "Educación",
    "shorts": {
        "a": {"title": "Rechazaron 2.000 millones… y hicieron casi el doble en un día",
              "description": "Take-Two dijo que no a Electronic Arts en 2008. Esta semana, GTA 6 vendió 3.790 millones en su primer día (estimación de Take-Two). La historia completa en el canal.\n#GTA6 #TakeTwo #shorts",
              "tags": ["gta 6", "take two", "electronic arts", "videojuegos", "negocios", "shorts"]},
        "b": {"title": "Compraron GTA por menos de 15 millones… hoy vende 3.790 en un día",
              "description": "En 1998, Take-Two se quedó con GTA al comprar BMG Interactive. La historia completa en el canal.\n#GTA6 #TakeTwo #shorts",
              "tags": ["gta 6", "take two", "gta", "rockstar games", "negocios", "shorts"]},
    },
}
