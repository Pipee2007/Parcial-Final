class Equipo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.puntos = 0
        self.pj = 0
        self.pg = 0
        self.pe = 0
        self.pp = 0
        self.gf = 0
        self.gc = 0

    def dg(self):
        return self.gf - self.gc


def registrar_partido(e1, g1, e2, g2):

    e1.pj += 1
    e2.pj += 1

    e1.gf += g1
    e1.gc += g2

    e2.gf += g2
    e2.gc += g1

    if g1 > g2:
        e1.pg += 1
        e2.pp += 1
        e1.puntos += 3

    elif g2 > g1:
        e2.pg += 1
        e1.pp += 1
        e2.puntos += 3

    else:
        e1.pe += 1
        e2.pe += 1
        e1.puntos += 1
        e2.puntos += 1

equipos = {
    "Colombia": Equipo("Colombia"),
    "Portugal": Equipo("Portugal"),
    "Uzbekistán": Equipo("Uzbekistán"),
    "RD Congo": Equipo("RD Congo")
}

print("GRUPO COLOMBIA - MUNDIAL 2026")

partidos = [
    ("Colombia", "Uzbekistán"),
    ("Portugal", "RD Congo"),
    ("Colombia", "Portugal"),
    ("Uzbekistán", "RD Congo"),
    ("Colombia", "RD Congo"),
    ("Portugal", "Uzbekistán")
]

for local, visitante in partidos:

    print(f"\nPartido: {local} vs {visitante}")

    goles_local = int(input(f"Goles de {local}: "))
    goles_visitante = int(input(f"Goles de {visitante}: "))

    registrar_partido(
        equipos[local],
        goles_local,
        equipos[visitante],
        goles_visitante
    )

tabla = sorted(
    equipos.values(),
    key=lambda x: (x.puntos, x.dg(), x.gf),
    reverse=True
)

print("\nTABLA DE POSICIONES\n")

print(f"{'Equipo':12} {'PJ':3} {'PG':3} {'PE':3} {'PP':3} {'GF':3} {'GC':3} {'DG':3} {'PTS':3}")

for e in tabla:
    print(
        f"{e.nombre:12} "
        f"{e.pj:3} "
        f"{e.pg:3} "
        f"{e.pe:3} "
        f"{e.pp:3} "
        f"{e.gf:3} "
        f"{e.gc:3} "
        f"{e.dg():3} "
        f"{e.puntos:3}"
    )