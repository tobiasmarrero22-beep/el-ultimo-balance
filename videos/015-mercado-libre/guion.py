# Vídeo 015 — Mercado Libre: del viaje al aeropuerto a perder 60.000 millones de valor (guion del 27-nov-2026)
# Tema elegido por el usuario (27-nov) tras analizar el canal: lo que mejor funciona son las marcas que todos conocen y el ángulo argentino
# (Short «1 de cada 3 autos en Argentina…», 2.170 vistas, el más visto). En español, «Mercado Libre historia» suma ~9,8 M de vistas en 2024-26.
#
# Hechos verificados (WebSearch, 27-nov-2026):
# - Marcos Galperin (n. 31-oct-1971) funda Mercado Libre el 2-ago-1999, con 27 años, en una cochera de Sadesa (la curtiembre familiar), en Saavedra.
#   Escribió el plan durante su MBA en Stanford. Su profesor de finanzas Jack McDonald le pidió a John Muse (cofundador de Hicks Muse) que el
#   estudiante lo llevara a su avión privado; en el trayecto Galperin le contó la idea y Muse quiso invertir (relato del propio Galperin; Wikipedia,
#   Forbes Argentina, El Cronista, iProUP). Noviembre de 1999: 7,6 M$ (iProUP; El Cronista: casi 8 M$ en dos rondas), con Hicks Muse entre los inversores.
# - Crisis argentina 2001-2002: el tráfico creció porque la gente sin acceso a su dinero vendía sus cosas en Mercado Libre (Stanford GSB, 2011).
#   Equilibrio en 2005 (Stanford GSB). Compra las operaciones de DeRemate en agosto de 2008.
# - Sept./oct. 2001: eBay entrega iBazar Brasil a cambio del 19,5 % de Mercado Libre (contrato en Justia; Computerworld).
# - Mercado Pago: lanzado en noviembre de 2003 en Argentina como pago con custodia (S-1 de 2007 ante la SEC).
# - Salida a bolsa en el Nasdaq el 10-ago-2007 a 18 $ por acción (S-1/A y 424B1, SEC).
# - Oct. 2016: eBay vende su participación (~18 %): 8,1 M de acciones a 168 $ ≈ 1.370 M$ (Motley Fool, SEC FWP del 12-oct-2016).
#   8,1 M × 1.462 $ (cierre del 16-nov-2026) ≈ 11.800 M$; × 2.645 $ (máximo de jul-2025) ≈ 21.400 M$.
# - Ago. 2020: supera a Vale y Petrobras y pasa a ser la empresa más valiosa de América Latina (Economatica vía CNN Brasil / DCI).
# - Máximo histórico: 2.645 $ por acción y ~132.500 M$ de valor (Investing.com, 1-jul-2025). 16-nov-2026: 1.462 $ y 73.540 M$.
#   2026: –24 % en el año y –35 % desde el máximo de 52 semanas (StockStory, 5-nov-2026). Marzo de 2026: Petrobras recupera el primer puesto
#   (Rio Times, Bloomberg Línea); después también BTG Pactual e Itaú la superan (Ámbito).
# - Mayo de 2025: Galperin anuncia que deja de ser CEO tras 26 años («cambio generacional»); desde el 1-ene-2026 es presidente ejecutivo y
#   Ariel Szarfsztejn, CEO (SEC 8-K y DEF 14A; Bloomberg Línea).
# - Brasil: más del 50 % de los ingresos de comercio; desde el 6-jun-2025 envío gratis desde 19 reales (antes 79) ante Shopee, Temu y Amazon
#   (Bloomberg Línea, Reuters vía The Star, InfoMoney). Aviones de carga exclusivos (737 de GOL en Brasil, MELI Air en México).
# - 3.er trimestre de 2026 (4-nov): ingresos +45 % (10.750 M$), margen operativo 6,3 % frente a casi 10 % un año antes, beneficio por acción por debajo
#   de lo esperado; el director financiero espera recuperar margen (Motley Fool, 24/7 Wall St., StockStory).
# - 2025: ingresos de 28.900 M$ (+39 %); Mercado Pago 12.600 M$; más de 80 M de compradores únicos en el 4.º trimestre (resultados de feb-2026).
VOICE = "i4Kar2uamCWyas8TAu31"  # Adán
SPEED = 1.0

# Fotos reales de Wikimedia Commons (lugares) e ilustraciones IA (escenas sin personas reales reconocibles). Prompts para la IA:
IMAGES = {
    "airport_drive": "Photorealistic cinematic still, night, 1999, view from the rear seat of an old sedan: a young man with both hands on the steering wheel is driving on a California highway toward a small airport, an older businessman in a dark suit sits in the back seat beside the camera, a private jet with lights on visible through the windshield, warm dashboard glow, documentary look, 16:9, no text, no logos, plain steering wheel without emblem",
    "garage_1999": "Photorealistic cinematic still, 1999, a tiny improvised office inside a garage in Buenos Aires, three young men in shirts working at bulky beige CRT computers on folding tables, tangled cables, a whiteboard with arrows, fluorescent light, night, documentary look, 16:9, no text, no logos",
    "phone_shopping": "Photorealistic cinematic still, 2020 lockdown, a woman at home on a sofa buying online on her smartphone, cardboard delivery boxes stacked by the door, soft window light, Latin American apartment, 16:9, no text, no logos, blank phone screen",
    "warehouse": "Photorealistic cinematic still, huge modern e-commerce fulfillment center at night, endless rows of shelves, yellow conveyor belts full of cardboard packages, workers in high-visibility vests, 16:9, no text, no logos",
    "trading_red": "Photorealistic cinematic still, dark trading floor, many monitors showing falling red stock charts, a worried trader with hands on his head in the background, 16:9, no text, no logos, no numbers",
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
    dict(id="s01", text="En julio de dos mil veinticinco, Mercado Libre valía ciento treinta y dos mil millones de dólares. Ninguna empresa nacida en Argentina había valido tanto.",
         visual=dict(type="num", start=0, end=132500, suffix=" M$", label="VALOR EN BOLSA DE MERCADO LIBRE (JULIO DE 2025)")),
    dict(id="s02", text="Hoy, a mediados de noviembre de dos mil veintiséis, vale unos setenta y cuatro mil millones. En un año y medio se evaporaron casi sesenta mil millones de dólares.",
         visual=dict(type="versus", title="VALOR EN BOLSA", left=["JULIO 2025", "132.500 M$"], right=["NOV. 2026", "≈ 73.500 M$"], mid="→", lcol="yellow", rcol="red")),
    dict(id="s03", text="Su fundador acaba de dejar de ser el director general. Y este año perdió el título de empresa más valiosa de América Latina.",
         visual=I("trading_red", pop=["–59.000 M$"], pop_col="red")),
    dict(id="s04", text="Para entender qué está pasando hay que volver al principio: a un estudiante argentino que se ofreció a llevar a un desconocido hasta el aeropuerto.",
         visual=I("airport_drive"), abre="P1: ¿Cómo nació Mercado Libre… y por qué hoy vale 60.000 millones menos?"),

    # --- 01 UN VIAJE AL AEROPUERTO ---
    dict(id="s05", text="Capítulo uno: un viaje al aeropuerto.", bloque="desarrollo", visual=T("01", "Un viaje al aeropuerto")),
    dict(id="s06", text="Mil novecientos noventa y nueve. Marcos Galperin, un porteño de veintisiete años, estudia un posgrado en negocios en la Universidad de Stanford, en California.",
         visual=I("stanford", cap="UNIVERSIDAD DE STANFORD")),
    dict(id="s07", text="Tiene una idea: hacer para América Latina lo que eBay, la página de subastas, estaba haciendo en Estados Unidos. Le falta lo más importante: dinero.",
         visual=dict(type="quote", text="UN EBAY\nPARA AMÉRICA LATINA")),
    dict(id="s07b", text="Su profesor de finanzas, Jack McDonald, lleva a clase a invitados de lujo. Según contó el propio Galperin, allí llegó a conocer a Warren Buffett, el inversor más famoso del mundo.",
         visual=dict(type="quote", text="EN ESA CLASE…\nWARREN BUFFETT")),
    dict(id="s08", text="Y un día, McDonald le consigue una oportunidad: otro inversor millonario, John Muse, viene a dar una charla, y alguien tiene que llevarlo después hasta su avión privado.",
         visual=dict(type="year", year="1999", sub="ALGUIEN TIENE QUE LLEVARLO AL AEROPUERTO")),
    dict(id="s09", text="Ese alguien es Galperin, y dos compañeros de clase se suben también al auto. En el camino le cuenta su idea. Y según el relato del propio Galperin, al despedirse, Muse le dice que le encanta y que quiere invertir.",
         visual=dict(type="quote", text="«ME ENCANTÓ TU IDEA.\nAVÍSAME CUANDO LANCEN»")),
    dict(id="s10", text="Lo cumple. En noviembre de mil novecientos noventa y nueve, Mercado Libre consigue siete millones seiscientos mil dólares, y uno de los que pone el dinero es el fondo de Muse.",
         visual=dict(type="num", start=0, end=7.6, dec=1, suffix=" M$", label="PRIMERA GRAN INVERSIÓN (NOVIEMBRE DE 1999)")),
    dict(id="s11", text="Para entonces, la empresa ya había arrancado en una cochera de la curtiembre de su familia, en el barrio porteño de Saavedra. Un garaje de Buenos Aires contra el gigante eBay.",
         visual=I("garage_1999", pop=["UNA COCHERA EN SAAVEDRA"])),
    dict(id="s12", text="Pero apenas unos meses después explota la burbuja de las empresas de internet. Y en Argentina se viene algo todavía peor.",
         visual=dict(type="stamp", text="BURBUJA PUNTOCOM", stamp="2000", col="red"), abre="P2: ¿Cómo sobrevivió a la crisis de 2001?"),

    # --- 02 EL CORRALITO ---
    dict(id="s13", text="Capítulo dos: el corralito.", visual=T("02", "El corralito")),
    dict(id="s14", text="Diciembre de dos mil uno. Argentina entra en una de las peores crisis de su historia, y el corralito deja a millones de personas sin poder sacar su dinero del banco.",
         visual=dict(type="year", year="2001", sub="EL CORRALITO")),
    dict(id="s15", text="Y pasa algo inesperado: mucha gente empieza a vender sus cosas en Mercado Libre para conseguir efectivo. En plena crisis, las visitas a la página crecen.",
         visual=I("buenos_aires", pop=["SIN EFECTIVO → A VENDER"]), cierra="P2"),
    dict(id="s16", text="Ese mismo año llega una sorpresa desde Estados Unidos: eBay, el gigante al que Galperin quería imitar, se convierte en su socio.",
         visual=dict(type="versus", title="2001", left=["EBAY", "EL GIGANTE"], right=["MERCADO LIBRE", "EL GARAJE"], mid="+", lcol="white", rcol="yellow")),
    dict(id="s17", text="eBay le entrega su página de subastas en Brasil a cambio del diecinueve coma cinco por ciento de Mercado Libre.",
         visual=dict(type="num", start=0, end=19.5, dec=1, suffix=" %", label="LA PARTE DE MERCADO LIBRE QUE SE QUEDA EBAY (2001)")),
    dict(id="s18", text="Guarda ese número, porque más adelante vas a ver lo que eBay hizo con él.",
         visual=dict(type="quote", text="GUARDA ESTE NÚMERO:\n19,5 %"), abre="P3: ¿Qué hizo eBay con su parte de Mercado Libre?"),
    dict(id="s19", text="Mientras tanto, Mercado Libre pelea por cada usuario con su gran rival, DeRemate. En dos mil cinco deja de perder dinero, y en dos mil ocho termina comprando las operaciones de su competidor.",
         visual=dict(type="timeline", title="LA GUERRA DE LAS SUBASTAS", points=[["1999", "Nacen los dos"], ["2005", "Deja de perder dinero"], ["2008", "Compra DeRemate"]], hl=2)),

    # --- 03 LA CONFIANZA ---
    dict(id="s20", text="Capítulo tres: la confianza.", visual=T("03", "La confianza")),
    dict(id="s21", text="Había un problema que en América Latina frenaba a todo el comercio por internet: la desconfianza. ¿Quién le paga por adelantado a un desconocido?",
         visual=dict(type="quote", text="¿QUIÉN LE PAGA POR ADELANTADO\nA UN DESCONOCIDO?")),
    dict(id="s22", text="En noviembre de dos mil tres, Mercado Libre lanza **Mercado Pago**: el comprador deja el dinero en manos de la empresa, y el vendedor solo cobra cuando el producto llega.",
         visual=dict(type="chat", title="# una compra en 2003", kicker="así funcionaba Mercado Pago", msgs=[
             ["comprador", "Listo, pagué. ¿Me lo mandás?"],
             ["Mercado Pago", "El dinero queda retenido hasta que recibas el producto", "alert"],
             ["vendedor", "Enviado."],
             ["comprador", "¡Llegó! Libero el pago."]])),
    dict(id="s23", text="Esa idea, pensada solo para dar confianza, terminó siendo un negocio enorme. En dos mil veinticinco, Mercado Pago facturó doce mil seiscientos millones de dólares.",
         visual=dict(type="num", start=0, end=12600, suffix=" M$", label="INGRESOS DE MERCADO PAGO (2025)")),
    dict(id="s23b", text="A fines de dos mil veinticinco lo usaban setenta y ocho millones de personas cada mes. Y además presta dinero: su cartera de créditos ya ronda los dieciocho mil millones de dólares.",
         visual=dict(type="bars", title="MERCADO PAGO", data=[["USUARIOS AL MES (M)", 78], ["CRÉDITOS (MIL M$)", 18]], dec=0)),
    dict(id="s24", text="Antes, en agosto de dos mil siete, Mercado Libre había salido a la bolsa en Nueva York, en el Nasdaq. Cada acción costaba dieciocho dólares.",
         visual=I("nasdaq", pop=["18 $ POR ACCIÓN"])),
    dict(id="s25", text="La empresa de la cochera de Saavedra cotizaba en el mismo mercado que Apple y Google. Y lo que venía era todavía más grande.",
         visual=dict(type="quote", text="DE UNA COCHERA\nAL NASDAQ"), abre="P4: ¿Cómo llegó a ser la empresa más valiosa de América Latina?"),

    # --- 04 EL TRONO ---
    dict(id="s26", text="Capítulo cuatro: el trono.", visual=T("04", "El trono")),
    dict(id="s27", text="La clave fue Brasil. Hoy, más de la mitad de lo que gana con el comercio electrónico sale de ese país, aunque la empresa naciera en Buenos Aires.",
         visual=dict(type="route", title="DE BUENOS AIRES A TODA LA REGIÓN", points={"Buenos Aires": [0.47, 0.84], "São Paulo": [0.66, 0.62],
                     "Bogotá": [0.36, 0.40], "Ciudad de México": [0.16, 0.26], "Santiago": [0.33, 0.80]},
                     routes=[["Buenos Aires", "São Paulo"], ["Buenos Aires", "Santiago"], ["Buenos Aires", "Bogotá"], ["Buenos Aires", "Ciudad de México"]])),
    dict(id="s28", text="Para entregar más rápido que nadie arma su propia red: almacenes gigantes, miles de camionetas y hasta aviones de carga que vuelan solo para Mercado Libre.",
         visual=I("warehouse", pop=["MERCADO ENVÍOS"])),
    dict(id="s29", text="Y entonces llega la pandemia. Con la gente encerrada en casa, millones de latinoamericanos compran por internet por primera vez.",
         visual=I("phone_shopping", pop=["2020"])),
    dict(id="s30", text="En agosto de dos mil veinte, Mercado Libre supera a la minera Vale y a la petrolera Petrobras y pasa a ser la empresa más valiosa de América Latina. Una empresa argentina por delante de los gigantes brasileños.",
         visual=dict(type="headline", kicker="AGOSTO DE 2020", text="Mercado Libre pasa a ser la empresa más valiosa de América Latina", mark="más valiosa", source="Paráfrasis de Economatica / CNN Brasil (agosto de 2020)"), cierra="P4"),
    dict(id="s31", text="Galperin se convierte en uno de los hombres más ricos del país. Y la acción que salió a dieciocho dólares llega a superar los dos mil seiscientos en dos mil veinticinco.",
         visual=dict(type="lines", title="PRECIO DE UNA ACCIÓN DE MERCADO LIBRE (DÓLARES)", x=["2007", "2016", "JUL 2025", "NOV 2026"],
                     series=[["ACCIÓN", [18, 168, 2645, 1462], "yellow"]])),
    dict(id="s32", text="Pero hubo alguien que se perdió casi todo ese viaje hacia arriba.",
         visual=dict(type="quote", text="ALGUIEN SE BAJÓ\nANTES DE TIEMPO")),

    # --- 05 EL ERROR DE EBAY ---
    dict(id="s33", text="Capítulo cinco: el error de eBay.", visual=T("05", "El error de eBay")),
    dict(id="s34", text="¿Recuerdas el diecinueve coma cinco por ciento de eBay? En octubre de dos mil dieciséis, eBay vendió todas sus acciones de Mercado Libre.",
         visual=dict(type="year", year="2016", sub="EBAY VENDE SU PARTE")),
    dict(id="s35", text="Ocho millones cien mil acciones, a ciento sesenta y ocho dólares cada una: unos mil trescientos setenta millones. Parecía un negocio redondo.",
         visual=dict(type="num", start=0, end=1370, suffix=" M$", label="LO QUE COBRÓ EBAY POR SU PARTE (OCTUBRE DE 2016)")),
    dict(id="s36", text="Pero esas mismas acciones valdrían hoy casi doce mil millones de dólares. Y en julio de dos mil veinticinco, más de veintiún mil millones.",
         visual=dict(type="bars", title="LAS ACCIONES QUE VENDIÓ EBAY (MILES DE MILLONES DE $)", data=[["LO QUE COBRÓ (2016)", 1.37], ["VALDRÍAN HOY", 11.8], ["EN EL MÁXIMO (2025)", 21.4]], dec=1), cierra="P3"),
    dict(id="s37", text="Galperin, en cambio, siguió al frente de su empresa durante veintiséis años. Hasta que, en mayo de dos mil veinticinco, anunció que dejaba el cargo.",
         visual=dict(type="quote", text="26 AÑOS\nCOMO DIRECTOR GENERAL"), abre="P5: ¿Qué pasó cuando se fue Galperin?"),

    # --- 06 SESENTA MIL MILLONES ---
    dict(id="s38", text="Capítulo seis: sesenta mil millones.", visual=T("06", "Sesenta mil millones")),
    dict(id="s39", text="El uno de enero de dos mil veintiséis, Galperin pasó a presidir el directorio y le dejó el puesto de director general a Ariel Szarfsztejn, hasta entonces jefe del área de comercio.",
         visual=dict(type="timeline", title="EL RELEVO", points=[["MAYO 2025", "Galperin anuncia el cambio"], ["1 ENE 2026", "Szarfsztejn, nuevo CEO"], ["NOV 2026", "La acción, en caída"]], hl=1)),
    dict(id="s40", text="Él lo llamó un cambio generacional. Pero el nuevo jefe heredó una guerra: en Brasil, la competencia de Shopee, Temu y Amazon se había vuelto feroz.",
         visual=dict(type="quote", text="SHOPEE · TEMU · AMAZON\nLA GUERRA DE BRASIL")),
    dict(id="s41", text="Para defenderse, Mercado Libre bajó el mínimo para el envío gratis en Brasil de setenta y nueve a diecinueve reales. Más pedidos… pero más pequeños y más caros de entregar.",
         visual=dict(type="versus", title="ENVÍO GRATIS EN BRASIL (DESDE JUNIO DE 2025)", left=["ANTES", "79 R$"], right=["AHORA", "19 R$"], mid="→", lcol="white", rcol="yellow")),
    dict(id="s41b", text="Amazon respondió igualando ese mínimo. Y cada paquete barato que viaja gratis se come una parte de la ganancia.",
         visual=dict(type="stamp", text="AMAZON IGUALA", stamp="19 R$", col="red")),
    dict(id="s42", text="El cuatro de noviembre de dos mil veintiséis presentó sus resultados: vendió un cuarenta y cinco por ciento más, pero su margen cayó de casi un diez a un seis por ciento. Ganó menos de lo esperado.",
         visual=dict(type="headline", kicker="4 DE NOVIEMBRE DE 2026", text="Mercado Libre vende un 45% más… pero gana menos de lo esperado", mark="gana menos", source="Paráfrasis de la prensa financiera (resultados del 3.er trimestre)")),
    dict(id="s43", text="La acción se hundió. A principios de noviembre ya perdía casi un veinticinco por ciento en el año.",
         visual=dict(type="num", start=0, end=-24, suffix=" %", label="LA ACCIÓN EN 2026 (A PRINCIPIOS DE NOVIEMBRE)")),
    dict(id="s44", text="Y el trono ya se había perdido en marzo: Petrobras volvió a ser la empresa más valiosa de América Latina, y después la superaron también dos bancos brasileños.",
         visual=dict(type="quote", text="PETROBRAS · BTG PACTUAL · ITAÚ\nPOR DELANTE"), cierra="P5"),
    dict(id="s45", text="Entonces, ¿es el principio del fin de Mercado Libre?",
         visual=I("trading_red"), abre="P6: ¿Es el principio del fin?"),

    # --- 07 ¿EL PRINCIPIO DEL FIN? ---
    dict(id="s46", text="Capítulo siete: ¿el principio del fin?", visual=T("07", "¿El principio del fin?")),
    dict(id="s47", text="No tan rápido. Mercado Libre sigue creciendo como pocas empresas del mundo: en dos mil veinticinco facturó casi veintinueve mil millones de dólares, un treinta y nueve por ciento más que el año anterior.",
         visual=dict(type="num", start=0, end=28.9, dec=1, suffix=" MIL M$", label="INGRESOS DE 2025 (+39 %)")),
    dict(id="s48", text="Y a fines de ese año ya superaba los ochenta millones de compradores. Casi el doble de toda la población de Argentina.",
         visual=dict(type="bars", title="MILLONES DE PERSONAS", data=[["HABITANTES DE ARGENTINA", 46], ["COMPRADORES", 80]], dec=0)),
    dict(id="s49", text="La empresa dice que el envío gratis es una inversión y que espera recuperar el margen pronto. El mercado, por ahora, duda.",
         visual=dict(type="stamp", text="¿INVERSIÓN O ERROR?", stamp="2026", col="yellow"), cierra="P6"),
    dict(id="s50", text="Lo que nadie discute es el camino: de una cochera en Saavedra a vender en toda América Latina en veintisiete años.",
         visual=I("garage_1999")),

    # --- CIERRE ---
    dict(id="s51", text="Así que la próxima vez que compres algo en Mercado Libre, acuérdate: todo empezó con un estudiante que se ofreció a llevar a un desconocido hasta el aeropuerto.",
         bloque="cierre", cierra="P1", visual=I("airport_drive")),
    dict(id="s52", text="Y tú, ¿crees que Mercado Libre va a recuperar el trono… o que su mejor momento ya pasó? Te leo en los comentarios.",
         visual=dict(type="quote", text="¿RECUPERA EL TRONO…\nO YA PASÓ SU MEJOR MOMENTO?")),
    dict(id="s53", text="Y si te gustan las historias de empresas que suben y caen, suscríbete: cada semana, un nuevo balance.",
         visual=I("warehouse")),
]

FALLBACK = {
    "s03": dict(type="stamp", text="–59.000 M$", stamp="EN UN AÑO Y MEDIO", col="red"),
    "s04": dict(type="quote", text="UN VIAJE\nAL AEROPUERTO"),
    "s06": dict(type="year", year="1999", sub="STANFORD, CALIFORNIA"),
    "s11": dict(type="quote", text="UNA COCHERA EN SAAVEDRA\nCONTRA EBAY"),
    "s15": dict(type="quote", text="SIN EFECTIVO\n→ A VENDER EN MERCADO LIBRE"),
    "s24": dict(type="stamp", text="NASDAQ", stamp="18 $ · 2007", col="yellow"),
    "s28": dict(type="quote", text="ALMACENES · CAMIONETAS\nAVIONES DE CARGA"),
    "s29": dict(type="year", year="2020", sub="LA PANDEMIA"),
    "s45": dict(type="quote", text="¿EL PRINCIPIO\nDEL FIN?"),
    "s50": dict(type="quote", text="DE UNA COCHERA\nA TODA AMÉRICA LATINA"),
    "s51": dict(type="quote", text="TODO EMPEZÓ\nCON UN VIAJE AL AEROPUERTO"),
    "s53": dict(type="quote", text="SUSCRÍBETE\nCADA SEMANA, UN NUEVO BALANCE"),
}

PRONUNCIA = {"Galperin": "Gálperin", "Stanford": "Stánford", "eBay": "ibéi", "Jack McDonald": "Yak Macdónald", "John Muse": "Yon Miús",
             "Muse": "Miús", "DeRemate": "De Remate", "Nasdaq": "Násdak", "Apple": "Ápel", "Google": "Gúgol", "São Paulo": "San Pablo",
             "Szarfsztejn": "Sárfstein", "Warren Buffett": "Uórren Bófet", "Shopee": "Shópi", "Temu": "Tému", "Amazon": "Ámazon", "Petrobras": "Petrobrás", "Vale": "Vále"}

# Shorts (pautas del 15-nov): cifra o conflicto en el primer segundo, 20–25 s, ángulo argentino, cierre hacia el largo.
SHORTS = {
    "a": {"bar": "EL ERROR DE EBAY", "scenes": [
        dict(id="a01", text="Mil trescientos setenta millones de dólares. Eso cobró eBay en dos mil dieciséis por vender su parte de Mercado Libre.", key="nasdaq"),
        dict(id="a02", text="Esas mismas acciones hoy valdrían casi doce mil millones. Y en dos mil veinticinco llegaron a valer más de veintiún mil.", key="trading_red"),
        dict(id="a03", text="eBay vendió demasiado pronto. La historia completa, en el vídeo del canal.", key="warehouse"),
    ]},
    "b": {"bar": "ASÍ NACIÓ MERCADO LIBRE", "scenes": [
        dict(id="b01", text="Un argentino de veintisiete años llevó a un millonario hasta el aeropuerto… y así nació Mercado Libre.", key="airport_drive"),
        dict(id="b02", text="En el camino le contó su idea. Meses después, ese inversor ponía dinero en una empresa que funcionaba en una cochera de Saavedra.", key="garage_1999"),
        dict(id="b03", text="En dos mil veinticinco llegó a valer ciento treinta y dos mil millones de dólares. La historia completa, en el vídeo del canal.", key="warehouse"),
    ]},
}
FALLBACK.update({
    "a01": dict(type="num", start=0, end=1370, suffix=" M$", label="LO QUE COBRÓ EBAY (2016)"),
    "a02": dict(type="num", start=0, end=11800, suffix=" M$", label="LO QUE VALDRÍAN HOY"),
    "a03": dict(type="quote", text="LA HISTORIA COMPLETA\nEN EL CANAL 👆"),
    "b01": dict(type="quote", text="UN VIAJE\nAL AEROPUERTO"), "b02": dict(type="quote", text="UNA COCHERA\nEN SAAVEDRA"),
    "b03": dict(type="num", start=0, end=132500, suffix=" M$", label="VALOR MÁXIMO (2025)"),
})

THUMBS = [
    dict(img="trading_red", zoom=1.1, cx=0.75, shade=["left", 235, 0.6], items=[
        ["text", 45, 40, "-60.000", 200, "red", "la"], ["text", 45, 270, "MILLONES", 150, "white", "la"], ["badge", 45, 470, 640, 590, "MERCADO LIBRE", 90]]),
    dict(img="trading_red", zoom=1.1, cx=0.75, shade=["left", 235, 0.6], items=[
        ["text", 45, 50, "132.000", 170, "yellow", "la"], ["text", 45, 250, "→ 74.000", 170, "red", "la"], ["badge", 45, 480, 520, 600, "MILLONES $", 95]]),
    dict(img="garage_1999", zoom=1.05, cx=0.6, shade=["left", 235, 0.62], items=[
        ["text", 45, 50, "DE UNA", 150, "white", "la"], ["text", 45, 220, "COCHERA…", 150, "white", "la"], ["text", 45, 420, "132.000 M$", 150, "yellow", "la"]]),
    dict(img="airport_drive", zoom=1.05, cx=0.7, shade=["left", 230, 0.6], items=[
        ["text", 45, 50, "UN VIAJE", 160, "white", "la"], ["text", 45, 240, "AL AEROPUERTO", 110, "yellow", "la"], ["badge", 45, 470, 700, 590, "= MERCADO LIBRE", 85]]),
    dict(img="trading_red", zoom=1.1, cx=0.75, shade=["left", 235, 0.6], items=[
        ["text", 45, 60, "¿SE CAE?", 210, "red", "la"], ["badge", 45, 360, 640, 480, "MERCADO LIBRE", 90]]),
    dict(img="warehouse", zoom=1.05, cx=0.5, shade=["left", 235, 0.62], items=[
        ["text", 45, 50, "-60.000 M$", 170, "red", "la"], ["text", 45, 270, "EN 18 MESES", 130, "white", "la"]]),
    dict(img="nasdaq", zoom=1.0, cx=0.5, shade=["left", 235, 0.6], items=[
        ["text", 45, 50, "18 $", 190, "white", "la"], ["text", 45, 270, "→ 2.645 $", 170, "yellow", "la"], ["badge", 45, 500, 470, 620, "¿Y AHORA?", 95]]),
    dict(img="garage_1999", zoom=1.05, cx=0.6, shade=["left", 235, 0.62], items=[
        ["text", 45, 50, "SAAVEDRA", 160, "white", "la"], ["text", 45, 240, "1999", 190, "yellow", "la"], ["stamp", "132.000 M$", 900, 560, -8, 110]]),
    dict(img="trading_red", zoom=1.1, cx=0.75, shade=["left", 235, 0.6], items=[
        ["text", 45, 50, "EBAY", 190, "white", "la"], ["text", 45, 270, "VENDIÓ ANTES", 140, "red", "la"], ["badge", 45, 480, 700, 600, "HOY: 11.800 M$", 95]]),
    dict(img="phone_shopping", zoom=1.05, cx=0.4, shade=["right", 235, 0.6], items=[
        ["text", 1235, 60, "80", 230, "yellow", "ra"], ["text", 1235, 320, "MILLONES", 130, "white", "ra"], ["text", 1235, 480, "DE CLIENTES", 100, "white", "ra"]]),
]
THUMBS_TOP = [1, 2, 4]

META = {
    "code": "015",
    "name": "Mercado Libre",
    "intro_chapter": "60.000 millones menos",
    "titles": [
        "¿Qué le está pasando a Mercado Libre?",
        "Mercado Libre perdió 60.000 millones en un año y medio. ¿Qué está pasando?",
        "Nació en una cochera de Saavedra… y llegó a valer 132.000 millones",
        "El viaje al aeropuerto que creó Mercado Libre (y la caída que nadie esperaba)",
    ],
    "description": "En julio de 2025, Mercado Libre valía 132.000 millones de dólares. Hoy vale unos 74.000 millones. La historia de cómo un estudiante argentino que llevó a un inversor al aeropuerto creó la empresa más valiosa de América Latina: el corralito, el pacto con eBay, Mercado Pago, la salida al Nasdaq, el trono de 2020, el error de eBay, la salida de Galperin como director general y la guerra del envío gratis en Brasil.",
    "sources": [
        "Wikipedia, Forbes Argentina, El Cronista e iProUP: fundación (2-ago-1999), la cochera de Saavedra, el viaje con John Muse y la primera inversión (nov-1999)",
        "Stanford GSB (2011): la crisis argentina de 2001-2002 y el punto de equilibrio de 2005; Wikipedia: compra de DeRemate (2008)",
        "Contrato eBay–MercadoLibre (Justia) y Computerworld: eBay entra con el 19,5 % (2001)",
        "SEC (S-1/A y 424B1 de 2007): Mercado Pago (nov-2003) y salida al Nasdaq a 18 $ (10-ago-2007)",
        "Motley Fool y SEC (FWP del 12-oct-2016): eBay vende 8,1 M de acciones a 168 $ (≈1.370 M$)",
        "CNN Brasil y DCI (Economatica): la empresa más valiosa de América Latina (ago-2020); Rio Times, Bloomberg Línea y Ámbito: pierde el puesto (2026)",
        "Investing.com (máximo de 2.645 $ y ~132.500 M$, jul-2025); cotización del 16-nov-2026 (1.462 $, 73.540 M$); StockStory (5-nov-2026)",
        "SEC (8-K de mayo de 2025 y DEF 14A de 2026) y Bloomberg Línea: Galperin, presidente ejecutivo; Ariel Szarfsztejn, CEO (1-ene-2026)",
        "Bloomberg Línea, Reuters e InfoMoney: envío gratis desde 19 reales en Brasil (jun-2025); Aviacionline y The Logistics World: aviones de carga",
        "Fotos vía Wikimedia Commons: «Stanford University Main Quad», de Steve Jurvetson (CC BY 2.0); «Nasdaq MarketSite», de ajay_suresh (CC BY 2.0); «Avenida 9 de Julio, Buenos Aires», de leonardo samrani (CC BY 2.0)",
        "Forbes Argentina e iProUP: Warren Buffett en la clase de Jack McDonald y los compañeros que fueron en el auto (relato de Galperin); Itaú BBA vía Buenos Aires Times: Amazon iguala el envío gratis",
        "MercadoLibre (resultados de 2025, feb-2026) y Motley Fool / StockStory / 24/7 Wall St. (resultados del 3.er trimestre de 2026, 4-nov-2026)",
    ],
    "disclosure": "Las escenas del viaje al aeropuerto, la cochera, el almacén, la compra por el móvil y la sala de bolsa son ilustraciones generadas con IA: no muestran personas ni lugares reales. Las fotos de Stanford, el Nasdaq y Buenos Aires son reales (Wikimedia Commons, créditos en las fuentes). Narración con voz sintética. Este vídeo cuenta la historia de una empresa: no es una recomendación de inversión.",
    "altered": "Sí",
    "hashtags": "#MercadoLibre #Galperin #Argentina",
    "tags": ["mercado libre", "historia de mercado libre", "marcos galperin", "mercado pago", "ebay", "empresas argentinas", "argentina",
             "acciones de mercado libre", "historia de empresas", "auge y caída", "el último balance"],
    "pinned": "¿Mercado Libre recupera el trono… o ya pasó su mejor momento? 👇",
    "playlist": "Auges y caídas",
    "category": "Educación",
    "shorts": {
        "a": {"title": "eBay vendió su parte de Mercado Libre por 1.370 millones. Hoy valdría casi 12.000",
              "description": "En 2016, eBay vendió sus 8,1 millones de acciones de Mercado Libre a 168 $. La historia completa en el canal.\nFuentes: Motley Fool, SEC (2016); cotización de noviembre de 2026. Algunas imágenes son ilustraciones generadas con IA. No es una recomendación de inversión.\n#MercadoLibre #eBay #shorts",
              "tags": ["mercado libre", "ebay", "acciones", "argentina", "shorts"]},
        "b": {"title": "Un argentino llevó a un millonario al aeropuerto… y así nació Mercado Libre",
              "description": "El viaje en auto con John Muse que terminó en la primera gran inversión de Mercado Libre (1999). La historia completa en el canal.\nFuentes: Forbes Argentina, El Cronista, Wikipedia. Imágenes ilustrativas generadas con IA.\n#MercadoLibre #Galperin #shorts",
              "tags": ["mercado libre", "marcos galperin", "argentina", "emprendedores", "shorts"]},
    },
}
