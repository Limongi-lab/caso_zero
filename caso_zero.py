import random
from dataclasses import dataclass

TAXA = 0.10
JANELA = 7


@dataclass(frozen=True)
class Evento:
    tipo: str
    dia: int
    creator: str = ""
    valor: float = 0.0


def motor(eventos):
    pago = {}
    ultimo = None
    atrib = None
    venda = 0.0
    for e in eventos:
        if e.tipo == "clique":
            ultimo = e
        elif e.tipo == "venda":
            atrib = None
            if ultimo and e.dia - ultimo.dia < JANELA:
                atrib = ultimo.creator
                venda = e.valor
                pago[atrib] = pago.get(atrib, 0) + e.valor * TAXA
        elif e.tipo == "reembolso" and atrib and e.valor >= venda:
            pago[atrib] -= venda * TAXA
    return {k: round(v, 2) for k, v in pago.items()}


def especificacao(eventos):
    pago = {}
    cliques = []
    atrib = None
    for e in eventos:
        if e.tipo == "clique":
            cliques.append(e)
        elif e.tipo == "venda":
            validos = [c for c in cliques if 0 <= e.dia - c.dia <= JANELA]
            atrib = validos[-1].creator if validos else None
            if atrib:
                pago[atrib] = pago.get(atrib, 0) + e.valor * TAXA
        elif e.tipo == "reembolso" and atrib:
            pago[atrib] -= e.valor * TAXA
    return {k: round(v, 2) for k, v in pago.items()}


def gerar(rng):
    dia = 0
    jornada = []
    for _ in range(rng.randint(2, 7)):
        dia += rng.randint(0, 5)
        tipo = rng.choice(["clique", "clique", "venda", "reembolso"])
        creator = rng.choice(["ana", "bia", "caio"]) if tipo == "clique" else ""
        valor = 0.0 if tipo == "clique" else float(rng.choice([50, 100, 250]))
        jornada.append(Evento(tipo, dia, creator, valor))
    return jornada


def diverge(jornada):
    return motor(jornada) != especificacao(jornada)


def reduzir(jornada):
    atual = list(jornada)
    mudou = True
    while mudou:
        mudou = False
        for i in range(len(atual)):
            cand = atual[:i] + atual[i + 1:]
            if cand and diverge(cand):
                atual, mudou = cand, True
                break
    return atual


def causa(jornada):
    # Limitacao do prototipo: este rotulo so distingue os dois bugs plantados
    # no motor. Com reembolso na jornada minima, e "reembolso parcial";
    # sem reembolso, e "borda da janela". Um bug diferente seria rotulado errado.
    return "reembolso parcial" if any(e.tipo == "reembolso" for e in jornada) else "borda da janela de atribuicao"


def main(n=5000, semente=7):
    rng = random.Random(semente)
    achados = {}
    testadas = 0
    for _ in range(n):
        j = gerar(rng)
        testadas += 1
        if diverge(j):
            m = reduzir(j)
            achados.setdefault(causa(m), m)
    print(f"{testadas} jornadas simuladas | {len(achados)} falhas distintas\n")
    for i, (nome, caso) in enumerate(achados.items(), 1):
        print(f"CASO ZERO #{i}: {nome}")
        for k, e in enumerate(caso, 1):
            extra = f" creator={e.creator}" if e.creator else ""
            valor = f" R${e.valor:.0f}" if e.valor else ""
            print(f"  {k}. dia {e.dia}: {e.tipo}{extra}{valor}")
        print(f"  esperado: {especificacao(caso)}")
        print(f"  obtido:   {motor(caso)}\n")


if __name__ == "__main__":
    main()
