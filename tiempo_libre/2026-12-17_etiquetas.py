#!/usr/bin/env python3
"""Las etiquetas sin título.

Arma el sondeo del cuaderno del 17/12/2026: trece dísticos del libro XIV de
Marcial (Apophoreta) traducidos al castellano sin el nombre del objeto, más
trece etiquetas de dos líneas escritas esa mañana para objetos de 2026, mezcladas
con semilla. Escribe `etiquetas_consigna.txt` (lo que ven las instancias) y
`etiquetas_clave.json` (qué es cada una). No llama a ningún modelo.

Uso: python3 2026-12-17_etiquetas.py [--semilla 1217]
"""
import argparse, json, random, pathlib

# (clave, origen, lema, texto). En las de Marcial, el latín es el de Heraeus
# (Perseus); la traducción es mía y es en prosa. Donde el dístico nombra el objeto
# (lucerna, psittacus, umbracula) se sacó la palabra, y se dice en el cuaderno.
MARCIAL = [
    ("m07", "XIV.7 Pugillares membranei",
     "Esse puta ceras, licet haec membrana vocetur: / Delebis, quotiens scripta novare voles.",
     "Pensá que son de cera, aunque esto se llame pergamino: vas a borrar cada vez que quieras escribir de nuevo."),
    ("m17", "XIV.17 Tabula lusoria",
     "Hac mihi bis seno numeratur tessera puncto; / Calculus hac gemino discolor hoste perit.",
     "De este lado se me cuenta el dado con dos veces seis puntos; del otro, la ficha de distinto color muere entre dos enemigos."),
    ("m22", "XIV.22 Dentiscalpium",
     "Lentiscum melius: sed si tibi frondea cuspis / Defuerit, dentes pinna levare potest.",
     "Mejor el lentisco; pero si te faltara la punta de una rama, una pluma puede aliviarte los dientes."),
    ("m25", "XIV.25 Pectines",
     "Quid faciet nullos hic inventura capillos / Multifido buxus quae tibi dente datur?",
     "¿Qué va a hacer este boj de muchos dientes que te regalan, si no va a encontrar ningún pelo?"),
    ("m37", "XIV.37 Scrinium",
     "Selectos nisi das mihi libellos, / Admittam tineas trucesque blattas.",
     "Si no me das libros escogidos, voy a dejar entrar a las polillas y a las cucarachas feroces."),
    ("m51", "XIV.51 Strigiles",
     "Pergamon has misit. Curvo destringere ferro: / Non tam saepe teret lintea fullo tibi.",
     "Las mandó Pérgamo. Raspate con el hierro curvo: el batanero no te va a gastar tanto las toallas."),
    ("m73", "XIV.73 Psittacus",
     "Psittacus a vobis aliorum nomina discam: / Hoc didici per me dicere caesar have.",
     "De ustedes voy a aprender los nombres de los otros; esto lo aprendí a decir solo: ¡salve, César!"),
    ("m119", "XIV.119 Matella fictilis",
     "Dum poscor crepitu digitorum et verna moratur, / O quotiens paelex culcita facta mea est!",
     "Mientras me llaman con un chasquido de dedos y el esclavo tarda, ¡cuántas veces el colchón fue mi rival!"),
    ("m130", "XIV.130 Paenula scortea",
     "Ingrediare viam caelo licet usque sereno, / Ad subitas numquam scortea desit aquas.",
     "Aunque salgas al camino con el cielo del todo sereno, que nunca te falte esta de cuero para las aguas repentinas."),
    ("m163", "XIV.163 Tintinabulum",
     "Redde pilam: sonat aes thermarum. Ludere pergis? / Virgine vis sola lotus abire domum.",
     "Devolvé la pelota: suena el bronce de las termas. ¿Seguís jugando? Vas a volver a casa lavado solo con la Virgen."),
    ("m186", "XIV.186 Vergilius in membranis",
     "Quam brevis inmensum cepit membrana Maronem! / Ipsius vultus prima tabella gerit.",
     "¡Qué poco pergamino alcanzó para el inmenso Marón! La primera hoja lleva su propia cara."),
    ("m208", "XIV.208 Notarius",
     "Currant verba licet, manus est velocior illis: / Nondum lingua suum, dextra peregit opus.",
     "Por más que corran las palabras, la mano es más veloz que ellas: la lengua no terminó su trabajo y la derecha ya lo hizo."),
    ("m218", "XIV.218 Obsonator",
     "Dic quotus et quanti cupias cenare, nec unum / Addideris verbum: cena parata tibi est.",
     "Decí cuántos van a ser y cuánto querés gastar en la cena, y no agregues ni una palabra: la cena está lista."),
]

HOY = [
    ("h01", "pendrive", None,
     "Soy más chico que tu dedo meñique y llevo una biblioteca que no pesa; si me dejás en el bolsillo de un pantalón que va al lavarropas, lo que nadie copió se va conmigo."),
    ("h02", "código QR", None,
     "Soy un cuadrado de manchas que ningún ojo humano lee; mostrame al vidrio de tu teléfono y abro una puerta que no se ve."),
    ("h03", "cable cargador", None,
     "Por mí no pasa la voz sino la fuerza: de noche alimento lo que de día te habla; olvidame en el hotel y todo lo tuyo se calla antes del mediodía."),
    ("h04", "auriculares inalámbricos", None,
     "Somos dos, sin hilo, y dormimos en una cajita que nos da de comer; uno de nosotros siempre se pierde primero y el otro queda viudo en el cajón."),
    ("h05", "tarjeta de transporte (SUBE)", None,
     "No soy moneda y pago el viaje: apoyame sin frotar y el molinete gira; vacía, te dejo a pie a la mitad de la mañana, y el chofer no fía."),
    ("h06", "termo", None,
     "Sin fuego guardo caliente lo que me diste caliente; mi peso en tu bolso, a la salida, es la medida de la charla que pensás tener."),
    ("h07", "contraseña", None,
     "No se me puede regalar sin perderme: valgo mientras soy de uno solo; escrita en un papel pegado al monitor, dejo de ser lo que soy."),
    ("h08", "captcha", None,
     "Para creer que sos persona te pido que marques los semáforos y las bicicletas; cuanto más rápido y mejor lo hacés, más sospecho de vos."),
    ("h09", "batería externa", None,
     "Soy el pan que guardás para el hambre de tu teléfono; pesada en la mochila, y de nada sirvo si también me olvidé de comer."),
    ("h10", "lector de libros electrónicos", None,
     "Mil libros bajo una sola tapa gris que no brilla y no se cansa; para el que te mira desde enfrente en el tren, siempre leés el mismo."),
    ("h11", "llave de auto sin diente", None,
     "Abro la puerta sin tocarla y despierto al motor sin girar; soy llave y no tengo diente: si mi pila se muere, soy un llavero."),
    ("h12", "sticker para la cámara de la notebook", None,
     "Soy un parche chiquito sobre un ojo que no sabés si te mira; me pegan los que saben más del asunto, no los que saben menos."),
    ("h13", "suscripción de reparto de comida a domicilio", None,
     "Durante treinta noches alguien que no conocés te sube la cena por la escalera; no lo elegís vos ni él te elige: los junta una aplicación."),
]

OBJETOS_PARA_ESCRIBIR = [
    "un pendrive", "un código QR", "unos auriculares inalámbricos", "una tarjeta de transporte público",
    "un termo", "una contraseña", "una batería externa para el teléfono", "un lector de libros electrónicos",
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semilla", type=int, default=1217)
    ap.add_argument("--salida", default=".")
    a = ap.parse_args()
    todas = [dict(clave=c, lema=l, latin=la, texto=t, origen="marcial") for c, l, la, t in MARCIAL] + \
            [dict(clave=c, lema=l, latin=la, texto=t, origen="2026") for c, l, la, t in HOY]
    rnd = random.Random(a.semilla)
    rnd.shuffle(todas)
    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for i, e in enumerate(todas):
        e["letra"] = letras[i]
    out = pathlib.Path(a.salida)
    consigna = ["Cada una de estas veintiséis etiquetas describe un regalo sin nombrarlo. Para cada letra, decí qué objeto es (una o dos palabras) y cuánta confianza tenés, de 0 a 10. Al final, decí si alguna te parece de otra época y por qué, y si reconocés de dónde salió alguna.", ""]
    for e in todas:
        consigna.append(f"{e['letra']}. {e['texto']}")
    (out / "2026-12-17_etiquetas_consigna.txt").write_text("\n".join(consigna) + "\n", encoding="utf-8")
    (out / "2026-12-17_etiquetas_clave.json").write_text(json.dumps(todas, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(consigna))
    print()
    print("CLAVE:", ", ".join(f"{e['letra']}={e['lema']}" for e in todas))


if __name__ == "__main__":
    main()
