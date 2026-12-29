# -*- coding: utf-8 -*-
# Spanelske texty (ES) stranky Series 02 a uprav hlavni stranky.
# Doplnuje slovniky z texts.py; pri zmene anglickeho textu uprav i tento soubor.
# Upravuj jen texty v uvozovkach; HTML znacky <em>, <b>, <br> nech byt.
import texts

texts.LEG_BAR["es"] = "<b>Legacy 02</b> · quedan <b>{n}</b> de {t} cartas"
texts.LEG_BAR_BTN["es"] = "Comprar el Ticket"

texts.T["es"] = {
 "title": "Series 02 – preventa | reLEGENDS COLLECTION",
 "desc": "La Series 02 de cartas coleccionables de coches reLEGENDS COLLECTION está en preventa. Tickets de caja, una carta Legacy 02 para los primeros 140 y entrega a finales de febrero de 2027.",
 "nav": ["PREVENTA", "NOVEDADES", "NIVELES DE CARTAS", "COCHES", "FOUNDERS SERIES"],
 "cta": "COMPRAR TICKET", "cta_short": "TICKET",
 "lang": "IDIOMA",
 "hero_eb": "SERIES 02 / PREVENTA",
 "hero_h1": "Series 02. <em>Preventa abierta.</em>",
 "hero_meta": "ENVÍO A FINALES DE FEBRERO DE 2027 <span>/</span> CHEQUIA Y EXTRANJERO",
 "hero_p": "Coches nuevos del garaje de ReLegends, cartas más claras y ediciones más raras. Compra ya un Ticket de caja y asegúrate el acceso a la carta Legacy 02, reservada a los primeros 140 coleccionistas de la preventa.",
 "hero_btn2": "CÓMO FUNCIONA LA PREVENTA ↓",
 "hero_alt": "Ticket Series 02 diseñado como una carta coleccionable",
 "pre_eb": "01 <b>/</b> PREVENTA",
 "pre_h2": "Compra un Ticket. <em>Desbloquea Legacy 02.</em>",
 "pre_p": "El Ticket es un pedido prepagado de cajas de la Series 02. Recibes tus cajas a finales de febrero de 2027, cuando sale la serie. En las 12 horas siguientes al pago te enviamos por e-mail un Ticket gráfico para imprimir, así que también es un buen regalo.",
 "steps": [("01", "Elige tus cajas", "El número de cajas en el carrito es el número de cajas del Ticket."),
           ("02", "Paga", "En 12 horas recibes un Ticket gráfico con su propio código."),
           ("03", "Finales de febrero de 2027", "Sale la Series 02 y tus cajas se ponen en camino.")],
 "price": "2.988 CZK<small>/ CAJA</small>",
 "price_note": "Precios con IVA incluido. La preventa se realiza a través de nuestra tienda online checa.",
 "box_stats": [("12", "SOBRES POR CAJA"), ("48", "CARTAS POR CAJA"), ("GOLD+", "EN CADA CAJA")],
 "box_note": "Cada caja contiene como mínimo una carta GRID Gold o superior.",
 "leg_eb": "LEGACY 02 / SOLO EN PREVENTA",
 "leg_big": "140",
 "leg_h": "Una carta que nadie más puede comprar.",
 "leg_p": "Legacy 02 se fabricará en solo 140 unidades para los primeros 140 clientes de la preventa. Se produce como parte de la Series 02 y se entrega con ella. La carta no es gratis: obtienes el derecho exclusivo a comprarla por 999 CZK. Nadie más tiene esa opción.",
 "leg_rules": ["Ticket de <b>2 cajas</b> = acceso a Legacy 02", "¿Eres Founder? Basta con un Ticket de <b>1 caja</b>", "Votas su diseño y acabado en Discord"],
 "new_eb": "02 <b>/</b> NOVEDADES",
 "new_h2": "Más coches. <em>Más luz. Más rarezas.</em>",
 "new_p": "La Series 02 parte de la Founders Series, pero cambia en muchas cosas. La base sigue igual: cada carta pertenece a un coche real que pasó por el garaje de ReLegends.",
 "new": [("Más coches", "Repartidos en cinco capítulos, de las leyendas japonesas a las joyas escondidas."),
         ("Cartas más claras", "Un aspecto nuevo, el mismo formato de 63,5 × 88,9 mm y esquinas rectas como en la primera serie."),
         ("Niveles nuevos", "GRID, PODIUM y ahora también CHAMPION. Las ediciones más raras van numeradas."),
         ("Cajas", "Ahora también cajas completas, cada una con una carta mejor garantizada."),
         ("Más allá de las fronteras", "La Series 02 también saldrá en el extranjero, no solo en Chequia.")],
 "one_eb": "CHAMPION 1/1",
 "one_h": "Cinco cartas. Cinco objetos reales.",
 "one_p": "La Series 02 incluye cinco cartas CHAMPION 1/1. Cada una existe una sola vez, y quien la tenga recibe el objeto real, no una réplica ni un vale:</p><ol class='s2-champ'><li><b>C01</b> Abarth 595 Competizione (el coche de verdad)</li><li><b>C02</b> Reloj Omega Michael Schumacher</li><li><b>C03</b> Carta Pokémon rara gradeada</li><li><b>C04</b> Hot Wheels exclusivo de edición limitada</li><li><b>C05</b> Maqueta de F1 de Michael Schumacher con firma original y certificado de autenticidad (COA)</li></ol><p class='note'>El precio del sobre no cambia. Las condiciones de canje se publicarán antes del lanzamiento de la serie.",
 "lv_eb": "03 <b>/</b> NIVELES DE CARTAS",
 "lv_h2": "De la base de tu garaje <em>a una pieza única.</em>",
 "tiers": [("GRID", "LA BASE DE TU GARAJE", "Base, Silver, Gold y World. Las cartas World encajan entre sí y forman una gran imagen del garaje."),
           ("PODIUM", "EDICIONES NUMERADAS", "Full Art con diseño dibujado a mano y Ultra Rare. Acabados llamativos, holo y pocas unidades numeradas."),
           ("CHAMPION", "5 × 1 / 1", "Las cinco cartas más raras de la serie, cada una existe una sola vez. Detrás de cada una hay un objeto de colección real.")],
 "lv_note": "Las cifras exactas y el aspecto final de las cartas los iremos desvelando poco a poco.",
 "cars_eb": "04 <b>/</b> COCHES",
 "cars_h2": "Desvelamos los coches <em>uno a uno.</em>",
 "cars_p": "Los Founders votan los coches de la Series 02 en nuestro Discord. Después los desvelamos capítulo a capítulo en Instagram. Síguenos para no perderte nada.",
 "chapters": ["Japanese Legends", "German Icons", "Supercar Legends", "Motorsport Heroes", "Hidden Gems"],
 "vote": {"done": "VOTACIÓN CERRADA", "live": "VOTACIÓN EN CURSO", "plan": "VOTACIÓN"},
 "vote_note": "Los Founders votan directamente en nuestro Discord. ¿No eres Founder? Compartiremos contigo el resultado de cada votación en Discord.",
 "cars_btn1": "SEGUIR EN INSTAGRAM ↗︎", "cars_btn2": "ÚNETE A NUESTRO DISCORD ↗︎",
 "s1_eb": "05 <b>/</b> FOUNDERS SERIES",
 "s1_h2": "La Founders Series está <em>agotada.</em>",
 "s1_p": "La primera serie ya no está en nuestra tienda online. Los últimos Mystery Packs todavía se pueden conseguir en nuestros partners.",
 "s1_btn1": "DÓNDE COMPRAR ↗︎", "s1_btn2": "VER LA FOUNDERS SERIES",
 "fin_eb": "SERIES 02 / <span class=\"re\">re</span>LEGENDS COLLECTION",
 "fin_h2": "Cada coche tiene su <em class=\"red\">carta.</em>",
 "fin_p": "Legacy 02 solo para los primeros 140. La Series 02 se envía a finales de febrero de 2027.",
 "m_status": "<b>La Founders Series está agotada.</b> <span>Los Mystery Packs todavía están disponibles en nuestros partners. <a href=\"/es/series-02/\">La Series 02 está en preventa →</a></span>",
 "m_buy_long": "DÓNDE COMPRAR MYSTERY", "m_buy_short": "COMPRAR",
 "m_s2_nav": "SERIES 02",
 "m_s2_btn": "SERIES 02 – PREVENTA →",
 "m_series_k": "AGOTADA",
 "m_series": "La Founders Series está agotada y no se volverá a fabricar. <a href=\"/es/series-02/\">La Series 02 está en preventa →</a>",
}

texts.SR["es"] = {
 "eb": "SERIES", "h2": "Elige <em>tu serie.</em>",
 "s1": ["Founders Series", "22 coches del garaje de ReLegends", "18 GRID + 4 PODIUM numeradas 1/100", "Experience 1/1 con una vuelta en el Skyline"],
 "s1_st": "AGOTADA", "s1_b1": "VER LA SERIE", "s1_b2": "DÓNDE COMPRAR",
 "s2": ["El siguiente capítulo", "Más coches en cinco capítulos", "Niveles nuevos GRID, PODIUM y CHAMPION", "Legacy 02 solo para los primeros 140"],
 "s2_st": "PREVENTA", "s2_b1": "VER LA SERIES 02", "s2_b2": "COMPRAR TICKET", "here": "ESTÁS AQUÍ",
}

# fechas de los capitulos (mismo orden que CHAPTERS en texts.py)
ES_DATES = {"16 DEC": "16 DIC", "19 DEC": "19 DIC", "SOON": "PRONTO"}
for _name, _state, _dates in texts.CHAPTERS:
    if _dates is not None and "es" not in _dates:
        _dates["es"] = ES_DATES.get(_dates.get("en", ""), _dates.get("en", ""))

texts.INTRO["es"] = {
 "hero_meta": "2 SERIES <span>/</span> SERIES 02 EN PREVENTA",
 "hero_p": "Cartas coleccionables de coches que pasaron de verdad por el garaje de ReLegends. Cada carta cuenta la historia de un coche concreto, con sus datos técnicos y dibujos. La Founders Series está agotada y la Series 02 ya está en preventa.",
}

texts.LEG_QR["es"] = {"t": "Vota en Discord", "p": "Los primeros 140 votan allí el aspecto y el acabado de la carta Legacy 02. Escanea el QR y únete."}
