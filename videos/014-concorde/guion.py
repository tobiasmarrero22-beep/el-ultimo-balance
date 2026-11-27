# Vídeo 014 — Concorde: el avión que cruzaba el Atlántico en 3 horas… y por qué hoy volamos más lento (guion del 27-nov-2026)
# Tema elegido por el usuario entre 4 opciones (ideas.md, tanda del 13-nov): EN 928 k (Beyond Sky) y 724 k (Airplane Mode); en español, nada.
#
# Hechos verificados (WebSearch, 27-nov-2026):
# - Primer vuelo: 2-mar-1969, Toulouse (Concorde 001, André Turcat); el británico 002, el 9-abr-1969. El soviético Tu-144 voló antes (31-dic-1968).
# - Servicio comercial: 21-ene-1976, a la vez desde Londres (Heathrow) y París (Orly). Se fabricaron 20 (2 prototipos, 2 de preserie, 16 de
#   serie); solo 14 volaron con pasajeros, todos en British Airways y Air France. Pan Am, TWA, American, Lufthansa, Qantas, Air India, Iran Air…
#   tenían pedidos no vinculantes y los cancelaron (Air Canada y United ya en 1972); la subida del combustible pesó mucho.
# - EE. UU.: en 1973 la FAA prohíbe el vuelo supersónico civil sobre tierra (el estampido sónico). Nueva York prohíbe el Concorde en JFK
#   (11-mar-1976); tribunales federales lo anulan y el Supremo levanta la prohibición el 17-oct-1977; primeros vuelos a JFK, 22-nov-1977.
# - Air France: París–Dakar–Río de Janeiro (21-ene-1976), París–Azores–Caracas (9-abr-1976), Ciudad de México vía Washington (1978); cerradas
#   hacia 1982 por baja demanda.
# - Mach 2,04 (unos 2.180 km/h) a unos 18.000 m (60.000 pies); Londres–Nueva York en algo menos de 3 h 30 (British Airways). Récord: Nueva York–
#   Londres en 2 h 52 min 59 s (7-feb-1996, FAI). Ida y vuelta Londres–Nueva York en 2003: unas 8.300 libras (≈ 12.000 dólares).
# - 25-jul-2000, vuelo 4590 de Air France (Gonesse): una pieza de titanio caída de un DC-10 de Continental revienta un neumático; un trozo perfora
#   un depósito de combustible; 113 muertos (109 a bordo y 4 en tierra). Flota en tierra; vuelve en noviembre de 2001.
# - Abril de 2003: retiro por ingresos en caída y costes de mantenimiento en alza (Airbus deja de dar soporte). Air France: último vuelo 31-may-2003;
#   British Airways: 24-oct-2003; último movimiento, Heathrow–Filton, 26-nov-2003.
# - Boom XB-1 rompe la barrera del sonido (28-ene-2025). Orden ejecutiva del 6-jun-2025 para derogar la prohibición de 1973; la FAA publica la
#   propuesta de norma el 2-jul-2026. NASA X-59: primer vuelo 28-oct-2025, supersónico (Mach 1,1) el 5-jun-2026. Boom Overture: 130 pedidos y
#   reservas (American 20, United, Japan Airlines), condicionados; entrada en servicio prevista hacia 2029-2030.
VOICE = "i4Kar2uamCWyas8TAu31"  # Adán
SPEED = 1.0

# Fotos reales de Wikimedia Commons (solo dominio público / CC0 / CC BY) y una ilustración IA (vidIQ; DubVoice dio 500 el 27-nov):
IMAGES = {  # el resto de las imágenes son fotos de Wikimedia Commons (fotos_creditos.json); esta se hizo con vidIQ (img_urls.txt)
    "concorde_takeoff": "Photorealistic cinematic documentary still, NOT a thumbnail: a white delta-wing supersonic airliner with a long pointed drooped nose taking off from a runway at golden hour, four engines glowing with afterburner, landing gear just leaving the ground, heat haze, 1980s airport in the background. Plain white aircraft without airline livery. Absolutely no text, no words, no letters, no logos, no numbers. Wide 16:9 movie frame.",
}

def I(key, cap=None, pop=None, **kw):
    d = dict(type="img", key=key)
    if cap: d["cap"] = cap
    if pop: d["pop"] = pop
    d.update(kw); return d

def T(num, text):
    return dict(type="title", num=num, text=text.upper(), name=text)

SCENES = [
    # --- GANCHO ---
    dict(id="s01", text="El siete de febrero de mil novecientos noventa y seis, un avión de pasajeros voló de Nueva York a Londres en dos horas y cincuenta y tres minutos.",
         visual=I("concorde_takeoff", pop=["NUEVA YORK → LONDRES", "2 H 53 MIN"])),
    dict(id="s02", text="Hoy, treinta años después, ese mismo viaje dura unas siete horas. En lo único que importa, la velocidad, hemos ido para atrás.",
         visual=dict(type="versus", title="NUEVA YORK → LONDRES", left=["1996", "2 h 53"], right=["HOY", "≈ 7 h"], mid="VS", lcol="yellow", rcol="red")),
    dict(id="s03", text="Ese avión se llamaba **Concorde**. Volaba al doble de la velocidad del sonido, tan alto que se veía la curva de la Tierra. Y llegó a volar a Río, a Caracas y a México.",
         visual=I("concorde_nose", pop=["MACH 2"])),
    dict(id="s04", text="Entonces, ¿por qué desapareció? ¿Y por qué ahora, en dos mil veintiséis, hay gente intentando traerlo de vuelta?",
         visual=dict(type="quote", text="¿POR QUÉ DESAPARECIÓ?\n¿POR QUÉ VUELVE?"),
         abre="P1: ¿Por qué desapareció el Concorde… y por qué quieren traerlo de vuelta?"),

    # --- 01 LA CARRERA ---
    dict(id="s05", text="Capítulo uno: la carrera.", bloque="desarrollo", visual=T("01", "La carrera")),
    dict(id="s06", text="Años sesenta. Las potencias compiten por todo: el espacio, la bomba… y también por el avión de pasajeros más rápido del mundo.",
         visual=dict(type="year", year="1962", sub="EMPIEZA LA CARRERA SUPERSÓNICA")),
    dict(id="s07", text="Reino Unido y Francia deciden hacerlo juntos. Es tan caro y tan arriesgado que ninguno de los dos se anima solo.",
         visual=dict(type="versus", title="UN AVIÓN, DOS PAÍSES", left=["REINO UNIDO", "BAC"], right=["FRANCIA", "AÉROSPATIALE"], mid="+", lcol="yellow", rcol="yellow")),
    dict(id="s08", text="Enfrente están los soviéticos, con su propio avión supersónico, el Tupolev ciento cuarenta y cuatro. Y los estadounidenses, con un proyecto de Boeing todavía más grande.",
         visual=dict(type="quote", text="TUPOLEV TU-144 · BOEING 2707\nLA CARRERA SUPERSÓNICA")),
    dict(id="s09", text="Los soviéticos ganan por poco: su avión vuela el último día de mil novecientos sesenta y ocho. El Concorde despega en Toulouse dos meses después, el dos de marzo de mil novecientos sesenta y nueve.",
         visual=dict(type="timeline", title="LOS PRIMEROS VUELOS", points=[["31 DIC 1968", "Tu-144 (URSS)"], ["2 MAR 1969", "Concorde (Toulouse)"], ["9 ABR 1969", "Concorde británico"]], hl=1)),
    dict(id="s10", text="Y el mundo se vuelve loco. Pan Am, TWA, Lufthansa, Qantas, Air India… más de una docena de aerolíneas reservan su Concorde.",
         visual=I("concorde_tail", pop=["MÁS DE 12 AEROLÍNEAS"])),
    dict(id="s11", text="Todo apunta a que en pocos años los aviones supersónicos van a ser lo normal. Pero entonces llegan dos problemas que nadie había calculado bien.",
         visual=I("concorde_cockpit"), abre="P2: ¿Qué dos problemas frenaron al Concorde?"),

    # --- 02 EL ESTAMPIDO ---
    dict(id="s12", text="Capítulo dos: el estampido.", visual=T("02", "El estampido")),
    dict(id="s13", text="El primero es el combustible. En mil novecientos setenta y tres llega la crisis del petróleo y los precios se disparan. Y el Concorde bebía queroseno como ningún otro avión.",
         visual=I("oil_crisis", pop=["CRISIS DEL PETRÓLEO"])),
    dict(id="s14", text="El segundo es el ruido. Al romper la barrera del sonido, un avión produce un estampido, un trueno que se oye en tierra y hace temblar las ventanas.",
         visual=dict(type="stamp", text="¡BOOM!", stamp="ESTAMPIDO SÓNICO", col="red")),
    dict(id="s15", text="En mil novecientos setenta y tres, Estados Unidos prohíbe los vuelos supersónicos civiles sobre tierra. El Concorde solo podría ir a toda velocidad encima del mar.",
         visual=dict(type="headline", kicker="ESTADOS UNIDOS · 1973", text="Prohibido volar más rápido que el sonido sobre tierra", mark="Prohibido", source="Paráfrasis de la norma de la FAA (1973)"), cierra="P2"),
    dict(id="s16", text="Las aerolíneas hacen cuentas y, una a una, cancelan sus pedidos. Al final, solo dos compran el avión: British Airways y Air France.",
         visual=dict(type="stamp", text="PEDIDOS CANCELADOS", stamp="1973", col="red")),
    dict(id="s17", text="Se fabrican apenas veinte Concordes. Y solo catorce llegan a volar con pasajeros.",
         visual=dict(type="bars", title="CONCORDES FABRICADOS", data=[["FABRICADOS", 20], ["CON PASAJEROS", 14]], dec=0)),
    dict(id="s18", text="Aun así, el veintiuno de enero de mil novecientos setenta y seis, dos Concordes despegan a la vez con pasajeros: uno desde Londres y otro desde París. ¿Y adónde iba el francés? A Sudamérica.",
         visual=dict(type="year", year="1976", sub="21 DE ENERO: PRIMEROS VUELOS CON PASAJEROS"), abre="P3: ¿Qué hacía el Concorde en Latinoamérica?"),

    # --- 03 RÍO, CARACAS Y MÉXICO ---
    dict(id="s19", text="Capítulo tres: Río, Caracas y México.", visual=T("03", "Río, Caracas y México")),
    dict(id="s20", text="El primer vuelo comercial de Air France fue París–Río de Janeiro, con una parada en Dakar, en África, para cargar combustible.",
         visual=I("rio_bay", cap="PARÍS → DAKAR → RÍO DE JANEIRO")),
    dict(id="s21", text="En abril de ese año sumó Caracas, con escala en las Azores. Y en mil novecientos setenta y ocho, Ciudad de México, pasando por Washington.",
         visual=dict(type="timeline", title="EL CONCORDE EN LATINOAMÉRICA", points=[["1976", "Río de Janeiro (vía Dakar)"], ["1976", "Caracas (vía Azores)"], ["1978", "México (vía Washington)"]], hl=2)),
    dict(id="s22", text="Las escalas existían por un motivo: el Concorde no tenía autonomía para cruzar distancias tan largas sin repostar.",
         visual=dict(type="quote", text="POCA AUTONOMÍA\n= ESCALAS PARA REPOSTAR")),
    dict(id="s23", text="Pero los asientos se llenaban poco. Hacia mil novecientos ochenta y dos, Air France cerró esas rutas. Era un lujo que no daba dinero.",
         visual=dict(type="stamp", text="RUTAS CERRADAS", stamp="1982", col="red"), cierra="P3"),
    dict(id="s24", text="El Concorde se quedó con lo único que sí funcionaba: unir Europa con Nueva York. Y ahí también tuvo que pelear… contra los vecinos.",
         visual=I("concorde_crowd"), abre="P4: ¿Por qué Nueva York no quería al Concorde?"),

    # --- 04 EL CLUB DE LOS RICOS ---
    dict(id="s25", text="Capítulo cuatro: el club de los ricos.", visual=T("04", "El club de los ricos")),
    dict(id="s26", text="En marzo de mil novecientos setenta y seis, Nueva York le prohíbe aterrizar en el aeropuerto Kennedy por el ruido. Las aerolíneas van a juicio.",
         visual=dict(type="headline", kicker="NUEVA YORK · 1976", text="El Concorde, prohibido en el aeropuerto Kennedy", mark="prohibido", source="Paráfrasis de la decisión de la Autoridad Portuaria (marzo de 1976)")),
    dict(id="s27", text="Ganan. En octubre de mil novecientos setenta y siete el Tribunal Supremo levanta la prohibición, y en noviembre aterrizan los primeros Concordes en Nueva York.",
         visual=dict(type="stamp", text="PERMITIDO", stamp="1977", col="yellow"), cierra="P4"),
    dict(id="s28", text="Desde entonces, el Concorde es el avión de las estrellas, los banqueros y los millonarios. Londres–Nueva York en menos de tres horas y media.",
         visual=I("concorde_cabin", pop=["MENOS DE 3 H 30"])),
    dict(id="s29", text="Volaba a dos mil ciento ochenta kilómetros por hora, a dieciocho mil metros de altura. Desde la ventanilla se veía el cielo casi negro y la curva de la Tierra.",
         visual=dict(type="num", start=0, end=2180, suffix=" km/h", label="VELOCIDAD DE CRUCERO (MACH 2,04)")),
    dict(id="s29b", text="A esa velocidad, el roce con el aire lo calentaba tanto que el avión se estiraba en pleno vuelo: entre doce y treinta centímetros, según la fuente. Sus tripulantes contaban que en la cabina se abría una rendija en la que cabía una gorra.",
         visual=dict(type="quote", text="SE ESTIRABA EN PLENO VUELO\n12-30 CM")),
    dict(id="s30", text="Por la diferencia horaria, salías de Londres por la mañana y llegabas a Nueva York, en hora local, antes de la hora a la que habías salido.",
         visual=dict(type="quote", text="SALÍAS A LAS 10:30\nLLEGABAS A LAS 9:30")),
    dict(id="s31", text="El precio iba a juego. En dos mil tres, un billete de ida y vuelta costaba unas ocho mil trescientas libras: alrededor de doce mil dólares.",
         visual=dict(type="num", start=0, end=12000, prefix="≈ ", suffix=" $", label="IDA Y VUELTA LONDRES–NUEVA YORK (2003)")),
    dict(id="s32", text="Y en mil novecientos noventa y seis llegó el récord: Nueva York–Londres en dos horas, cincuenta y dos minutos y cincuenta y nueve segundos. Nadie lo ha superado en un avión de pasajeros.",
         visual=dict(type="stamp", text="2 H 52 MIN 59 S", stamp="RÉCORD · 1996", col="yellow")),
    dict(id="s33", text="Parecía que el Concorde iba a volar para siempre. Hasta que una tarde de verano, todo cambió en noventa segundos.",
         visual=I("concorde_takeoff"), abre="P5: ¿Qué pasó en esos noventa segundos?"),

    # --- 05 NOVENTA SEGUNDOS ---
    dict(id="s34", text="Capítulo cinco: noventa segundos.", visual=T("05", "Noventa segundos")),
    dict(id="s35", text="Veinticinco de julio de dos mil. El vuelo cuatro mil quinientos noventa de Air France despega de París rumbo a Nueva York.",
         visual=dict(type="year", year="2000", sub="25 DE JULIO · VUELO 4590")),
    dict(id="s36", text="Minutos antes, por esa misma pista había despegado otro avión, un DC-diez de Continental, que perdió una pequeña pieza de titanio.",
         visual=I("concorde_wheels", pop=["UNA PIEZA DE TITANIO"])),
    dict(id="s37", text="El Concorde la pisa a toda velocidad. Revienta un neumático, y un trozo de goma golpea el ala con tanta fuerza que rompe un depósito de combustible. Se incendia.",
         visual=dict(type="timeline", title="LO QUE PASÓ", points=[["1", "Pisa la pieza de titanio"], ["2", "Revienta un neumático"], ["3", "Se rompe un depósito"]], hl=2)),
    dict(id="s38", text="El avión cae sobre un hotel en Gonesse, a las afueras de París. Mueren las ciento nueve personas a bordo y cuatro en tierra. Ciento trece víctimas.",
         visual=dict(type="num", start=0, end=113, label="VÍCTIMAS DEL VUELO 4590 (109 A BORDO Y 4 EN TIERRA)"), cierra="P5"),
    dict(id="s39", text="Todos los Concordes se quedan en tierra durante más de un año, mientras les refuerzan los depósitos y cambian los neumáticos.",
         visual=dict(type="stamp", text="EN TIERRA", stamp="2000-2001", col="red")),
    dict(id="s40", text="Vuelven en noviembre de dos mil uno, pocas semanas después de los atentados del once de septiembre. Y justo cuando casi nadie quería subirse a un avión.",
         visual=I("concorde_livery"), abre="P6: ¿Qué terminó de matar al Concorde?"),

    # --- 06 EL ÚLTIMO VUELO ---
    dict(id="s41", text="Capítulo seis: el último vuelo.", visual=T("06", "El último vuelo")),
    dict(id="s42", text="En abril de dos mil tres, British Airways y Air France anuncian el final. Los motivos: cada vez menos pasajeros y un mantenimiento cada vez más caro.",
         visual=dict(type="headline", kicker="ABRIL DE 2003", text="British Airways y Air France retiran el Concorde", mark="retiran", source="Paráfrasis de los anuncios de las aerolíneas (abril de 2003)")),
    dict(id="s43", text="Además, Airbus, la heredera de los fabricantes, deja de dar soporte técnico. Sin piezas, un avión de treinta años no puede volar.",
         visual=dict(type="quote", text="SIN PIEZAS\nSIN SOPORTE")),
    dict(id="s44", text="Air France hace su último vuelo el treinta y uno de mayo de dos mil tres. British Airways, el veinticuatro de octubre. Miles de personas lo despiden en los aeropuertos.",
         visual=dict(type="timeline", title="EL FINAL", points=[["31 MAY 2003", "Air France: último vuelo comercial"], ["24 OCT 2003", "British Airways: último vuelo comercial"], ["26 NOV 2003", "Último despegue, a un museo"]], hl=1), cierra="P6"),
    dict(id="s44b", text="El último despegue llegó el veintiséis de noviembre de dos mil tres: el último Concorde fabricado voló de Londres a Filton, cerca de Bristol, la fábrica donde había nacido.",
         visual=dict(type="stamp", text="ÚLTIMO DESPEGUE", stamp="26-11-2003", col="yellow")),
    dict(id="s45", text="Hoy los Concordes están en museos de Europa y Estados Unidos. Y desde entonces, ningún avión de pasajeros ha vuelto a volar más rápido que el sonido.",
         visual=I("concorde_museum", pop=["NINGUNO DESDE 2003"]), abre="P7: ¿Puede volver el vuelo supersónico?"),

    # --- 07 EL REGRESO ---
    dict(id="s46", text="Capítulo siete: ¿el regreso?", visual=T("07", "¿El regreso?")),
    dict(id="s47", text="Pero la historia no terminó. En enero de dos mil veinticinco, el avión de pruebas XB-uno, de la empresa estadounidense Boom, rompió la barrera del sonido.",
         visual=dict(type="year", year="2025", sub="BOOM XB-1 ROMPE LA BARRERA DEL SONIDO")),
    dict(id="s48", text="Boom quiere fabricar un avión de pasajeros supersónico, el Overture. Dice tener ciento treinta pedidos y reservas, de American Airlines, United y Japan Airlines, aunque todos con condiciones.",
         visual=dict(type="num", start=0, end=130, label="PEDIDOS Y RESERVAS DEL BOOM OVERTURE (CONDICIONADOS)")),
    dict(id="s49", text="En junio de dos mil veinticinco, Estados Unidos ordenó levantar la prohibición de mil novecientos setenta y tres. Y en julio de dos mil veintiséis, el regulador propuso las nuevas normas.",
         visual=dict(type="timeline", title="LA PROHIBICIÓN DE 1973", points=[["1973", "Se prohíbe sobre tierra"], ["JUN 2025", "Orden para levantarla"], ["JUL 2026", "Propuesta de nuevas normas"]], hl=2)),
    dict(id="s50", text="La clave es el ruido. La NASA prueba el X-cincuenta y nueve, un avión con una nariz larguísima diseñado para que el estampido suene como un golpe suave. En junio de dos mil veintiséis superó la velocidad del sonido.",
         visual=I("x59", cap="NASA X-59 · TRAS SU PRIMER VUELO (OCTUBRE DE 2025)", pop=["UN GOLPE SUAVE, NO UN TRUENO"])),
    dict(id="s51", text="Si todo sale bien, Boom espera tener pasajeros hacia el final de esta década. Pero los mismos dos problemas que hundieron al Concorde siguen ahí: el combustible y el precio del billete.",
         visual=dict(type="quote", text="COMBUSTIBLE · PRECIO\nLOS MISMOS PROBLEMAS"), cierra="P7"),

    # --- CIERRE ---
    dict(id="s52", text="Así que la próxima vez que pases siete horas en un avión para cruzar el Atlántico, acuérdate: hace treinta años se podía hacer en menos de tres.", bloque="cierre", cierra="P1",
         visual=dict(type="versus", title="CRUZAR EL ATLÁNTICO", left=["CONCORDE", "< 3 h 30"], right=["HOY", "≈ 7 h"], mid="VS", lcol="yellow", rcol="red")),
    dict(id="s53", text="¿Tú pagarías el triple por llegar en la mitad de tiempo? Cuéntamelo en los comentarios.",
         visual=dict(type="quote", text="¿PAGARÍAS EL TRIPLE\nPOR LLEGAR EN LA MITAD?")),
    dict(id="s54", text="Y si te gustan estas historias de empresas e inventos que suben y caen, suscríbete: cada semana, un nuevo balance.",
         visual=I("concorde_parked")),
]

FALLBACK = {
    "s01": dict(type="num", start=0, end=173, suffix=" min", label="NUEVA YORK → LONDRES · 7 DE FEBRERO DE 1996"),
    "s03": dict(type="num", start=0, end=2180, suffix=" km/h", label="MACH 2: EL DOBLE DE LA VELOCIDAD DEL SONIDO"),
    "s36": dict(type="quote", text="UNA PIEZA DE TITANIO\nEN LA PISTA"),
    "s10": dict(type="quote", text="PAN AM · TWA · LUFTHANSA\nQANTAS · AIR INDIA"),
    "s11": dict(type="quote", text="DOS PROBLEMAS\nQUE NADIE CALCULÓ"),
    "s13": dict(type="year", year="1973", sub="CRISIS DEL PETRÓLEO"),
    "s20": dict(type="quote", text="PARÍS → DAKAR\n→ RÍO DE JANEIRO"),
    "s24": dict(type="quote", text="EUROPA ↔ NUEVA YORK"),
    "s28": dict(type="quote", text="LONDRES → NUEVA YORK\nMENOS DE 3 H 30"),
    "s33": dict(type="quote", text="90 SEGUNDOS"),
    "s40": dict(type="year", year="2001", sub="VUELVE EN NOVIEMBRE, TRAS EL 11-S"),
    "s45": dict(type="stamp", text="AL MUSEO", stamp="2003", col="yellow"),
    "s50": dict(type="quote", text="NASA X-59\nUN GOLPE SUAVE, NO UN TRUENO"),
    "s54": dict(type="quote", text="SUSCRÍBETE\nCADA SEMANA, UN NUEVO BALANCE"),
    "s52": dict(type="versus", title="CRUZAR EL ATLÁNTICO", left=["CONCORDE", "< 3 h 30"], right=["HOY", "≈ 7 h"], mid="VS", lcol="yellow", rcol="red"),
}

PRONUNCIA = {"Concorde": "Concord", "Toulouse": "Tulús", "Tupolev": "Túpolev", "Boeing": "Bóing", "Pan Am": "Pan Am", "TWA": "te dóble u a",
             "Lufthansa": "Lufthansa", "Qantas": "Kuántas", "Air India": "Er India", "British Airways": "Brítish Érgüeis", "Air France": "Er Frans",
             "Dakar": "Dakar", "Kennedy": "Kénedi", "Gonesse": "Gonés", "Continental": "Continental", "Airbus": "Érbus", "Boom": "Bum",
             "Overture": "Óverchur", "American Airlines": "Américan Érlains", "United": "Iunáited", "Japan Airlines": "Yapán Érlains",
             "XB-uno": "equis be uno", "X-cincuenta y nueve": "equis cincuenta y nueve", "DC-diez": "de ce diez"}

# Shorts (pautas del 15-nov): cifra o conflicto en el primer segundo, 20–25 s, ángulo latino, bucle y cierre hacia el largo.
SHORTS = {
    "a": {"bar": "MÁS LENTOS QUE EN 1996", "scenes": [
        dict(id="a01", text="Dos horas y cincuenta y tres minutos. Eso tardó un avión de pasajeros en ir de Nueva York a Londres en mil novecientos noventa y seis.", key="concorde_takeoff"),
        dict(id="a02", text="Hoy ese viaje dura unas siete horas. El Concorde dejó de volar en dos mil tres, y nadie lo reemplazó.", key="concorde_museum"),
        dict(id="a03", text="La historia completa, en el vídeo del canal.", key="concorde_crowd"),
    ]},
    "b": {"bar": "EL CONCORDE EN LATINOAMÉRICA", "scenes": [
        dict(id="b01", text="El avión más rápido de la historia volaba a Río de Janeiro, a Caracas y a Ciudad de México.", key="rio_bay"),
        dict(id="b02", text="Era el Concorde, de Air France, a finales de los setenta. Cruzaba el Atlántico al doble de la velocidad del sonido.", key="concorde_nose"),
        dict(id="b03", text="En mil novecientos ochenta y dos esas rutas se cerraron. La historia completa, en el vídeo del canal.", key="concorde_crowd"),
    ]},
}
FALLBACK.update({
    "a01": dict(type="num", start=0, end=173, suffix=" min", label="NUEVA YORK → LONDRES (1996)"), "a02": dict(type="versus", title="HOY", left=["1996", "2 h 53"], right=["HOY", "≈ 7 h"], mid="VS", lcol="yellow", rcol="red"),
    "a03": dict(type="quote", text="LA HISTORIA COMPLETA\nEN EL CANAL 👆"),
    "b01": dict(type="quote", text="RÍO · CARACAS\nCIUDAD DE MÉXICO"), "b02": dict(type="num", start=0, end=2180, suffix=" km/h", label="CONCORDE"),
    "b03": dict(type="quote", text="LA HISTORIA COMPLETA\nEN EL CANAL 👆"),
})

THUMBS = [
    dict(img="concorde_takeoff", zoom=1.05, cx=0.7, cy=0.3, shade=["left", 240, 0.6], items=[
        ["text", 45, 40, "3 H", 230, "yellow", "la"], ["text", 45, 300, "→ 7 H", 200, "white", "la"], ["badge", 45, 560, 470, 680, "¿POR QUÉ?", 95]]),
    dict(img="concorde_museum", zoom=1.15, cx=0.85, cy=0.55, shade=["left", 235, 0.62], items=[
        ["text", 45, 60, "MÁS LENTOS", 150, "white", "la"], ["text", 45, 250, "QUE EN", 150, "white", "la"], ["text", 45, 440, "1996", 190, "yellow", "la"]]),
    dict(img="concorde_crowd", zoom=1.1, cx=0.6, cy=0.3, shade=["left", 220, 0.55], items=[
        ["text", 45, 60, "2 H 53", 210, "yellow", "la"], ["text", 45, 330, "NY → LONDRES", 100, "white", "la"], ["stamp", "RÉCORD", 960, 560, -10, 120]]),
    dict(img="concorde_cabin", zoom=1.05, cx=0.5, shade=["left", 235, 0.65], items=[
        ["text", 45, 60, "12.000 $", 190, "yellow", "la"], ["text", 45, 320, "POR UN", 130, "white", "la"], ["text", 45, 480, "BILLETE", 130, "white", "la"]]),
    dict(img="concorde_nose", zoom=1.1, cx=0.7, shade=["left", 220, 0.55], items=[
        ["text", 45, 60, "MACH 2", 220, "yellow", "la"], ["badge", 45, 360, 560, 490, "DESAPARECIÓ", 100]]),
    dict(img="concorde_museum", zoom=1.15, cx=0.85, cy=0.55, shade=["left", 235, 0.62], items=[
        ["text", 45, 60, "EL AVIÓN", 170, "white", "la"], ["text", 45, 290, "QUE", 170, "white", "la"], ["text", 45, 500, "PERDIMOS", 150, "red", "la"]]),
    dict(img="concorde_wheels", zoom=1.1, cx=0.5, shade=["left", 230, 0.6], items=[
        ["text", 45, 60, "90", 260, "red", "la"], ["text", 45, 360, "SEGUNDOS", 150, "white", "la"]]),
    dict(img="concorde_takeoff", zoom=1.05, cx=0.7, cy=0.3, shade=["left", 240, 0.6], items=[
        ["text", 45, 60, "NY → LONDRES", 110, "white", "la"], ["text", 45, 220, "2 H 53", 220, "yellow", "la"], ["badge", 45, 520, 430, 640, "EN 1996", 90]]),
    dict(img="rio_bay", zoom=1.05, cx=0.5, shade=["left", 225, 0.6], items=[
        ["text", 45, 60, "VOLABA", 160, "white", "la"], ["text", 45, 270, "A RÍO", 200, "yellow", "la"], ["badge", 45, 540, 560, 660, "Y A MÉXICO", 95]]),
    dict(img="concorde_museum", zoom=1.15, cx=0.85, cy=0.55, shade=["left", 235, 0.62], items=[
        ["text", 45, 60, "NADIE", 200, "white", "la"], ["text", 45, 320, "LO SUPERÓ", 160, "yellow", "la"], ["stamp", "RETIRADO", 900, 560, -10, 110]]),
]
THUMBS_TOP = [1, 8, 3]

META = {
    "code": "014",
    "name": "Concorde",
    "intro_chapter": "Más lentos que en 1996",
    "titles": [
        "Hace 30 años volábamos más rápido que hoy. ¿Qué pasó?",
        "En 1996 cruzábamos el Atlántico en 3 horas. ¿Por qué hoy tardamos 7?",
        "El avión más rápido de la historia volaba a Río, Caracas y México… y desapareció",
        "Concorde: el avión que nos hizo más rápidos que nunca (y por qué lo perdimos)",
    ],
    "description": "En 1996, un avión de pasajeros fue de Nueva York a Londres en 2 horas y 53 minutos. Hoy ese viaje dura unas 7 horas. La historia del Concorde: la carrera contra soviéticos y estadounidenses, el estampido sónico que lo prohibió sobre tierra, sus vuelos a Río, Caracas y México, el club de los millonarios, el accidente de 2000, su retiro en 2003 y los aviones que hoy intentan traer de vuelta el vuelo supersónico.",
    "sources": [
        "British Airways y Air France: historia del Concorde, primeros vuelos con pasajeros (21-ene-1976), rutas y retiro (2003)",
        "BAE Systems y Flightradar24: primeros vuelos del Concorde (2-mar-1969 y 9-abr-1969); 20 aviones fabricados, 14 en servicio",
        "FAA (1973): prohibición del vuelo supersónico civil sobre tierra; Airways Magazine y Environmental Law Reporter (1976-1977): el Concorde en JFK",
        "Air France y Key Aero: rutas a Río de Janeiro (vía Dakar), Caracas (vía Azores) y Ciudad de México (vía Washington)",
        "FAI y Airline Ratings: récord Nueva York–Londres (2 h 52 min 59 s, 7-feb-1996); Phys.org: precio del billete en 2003",
        "Aerospaceweb.org: dilatación del fuselaje del Concorde a Mach 2 (12-30 cm según la fuente); This Day in Aviation: último vuelo, G-BOAF a Filton (26-nov-2003)",
        "Britannica y Aviation Safety Network: vuelo 4590 de Air France (25-jul-2000), causas y víctimas",
        "Boom Supersonic: XB-1 supersónico (28-ene-2025) y pedidos del Overture; AIAA y Travel Weekly: orden ejecutiva del 6-jun-2025; Federal Register (2-jul-2026)",
        "NASA: X-59, primer vuelo (28-oct-2025) y primer vuelo supersónico (5-jun-2026)",
        "Fotos vía Wikimedia Commons: «Formerly very expensive seats. Concorde G-BOAG», de Clemens Vasters (CC BY 2.0); «British Airways Concorde at LAX», de Fitzgerald Whitney, Los Angeles Times / UCLA Library (CC BY 4.0); «Concorde - Intrepid Sea, Air & Space Museum», de Miguel Mendez (CC BY 2.0); «Concorde - Undercarriage and cooling fans embedded in the wheel rims», de Jorge Láscar (CC BY 2.0); «Concorde cockpit», de NH53 (CC BY 2.0); «Concorde at the Museum of Flight, Seattle», de Frank Kovalchek (CC BY 2.0); «Concorde at Sinsheim tail landing gear», de AlfvanBeem (CC0); «Concorde G-BOAG tail at the Museum of Flight», de WrongConcordeBro (CC0); «Rio skyline and Cristo Redentor from Sugarloaf Mountain», de Wilfredor (CC0); cola en una gasolinera (1973-1974), de David Falconer, Documerica / Archivos Nacionales de EE. UU. (dominio público); «Concorde G-BOAB, and other aircraft at Heathrow», de Mike McBey (CC BY 2.0); «X-59 Arrives at NASA Armstrong Following First Flight», NASA / Genaro Vavuris (dominio público)",
    ],
    "disclosure": "La escena del Concorde despegando al atardecer es una ilustración generada con IA: no muestra un vuelo real. El resto son fotos reales (Wikimedia Commons, créditos en las fuentes) de aviones conservados en museos y de escenas de la época, no de los vuelos concretos que se narran. Narración con voz sintética.",
    "altered": "Sí",
    "hashtags": "#Concorde #Aviones #Historia",
    "tags": ["concorde", "historia del concorde", "avión supersónico", "concorde río de janeiro", "boom overture", "nasa x-59", "aviación",
             "historia de empresas", "auge y caída", "inventos", "el último balance"],
    "pinned": "¿Pagarías el triple por cruzar el Atlántico en la mitad de tiempo? ✈️ Cuéntamelo 👇",
    "playlist": "Auges y caídas",
    "category": "Educación",
    "shorts": {
        "a": {"title": "En 1996 cruzábamos el Atlántico en 2 h 53. Hoy tardamos 7",
              "description": "El Concorde dejó de volar en 2003 y nadie lo reemplazó. La historia completa en el canal.\nFuentes: FAI (récord de 1996), British Airways.\n#Concorde #Aviones #shorts",
              "tags": ["concorde", "aviones", "avión supersónico", "historia", "shorts"]},
        "b": {"title": "El avión más rápido de la historia volaba a Río, Caracas y México",
              "description": "Las rutas del Concorde de Air France en Latinoamérica (1976-1982). La historia completa en el canal.\nFuentes: Air France, Key Aero.\n#Concorde #Latinoamérica #shorts",
              "tags": ["concorde", "río de janeiro", "caracas", "méxico", "aviones", "shorts"]},
    },
}
