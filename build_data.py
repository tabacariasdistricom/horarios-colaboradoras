"""OBSOLETO desde 2026-12-07: o data.js passou a ser gerado pelo Terminal de Dados (Apps > App de horarios), que junta a
rotacao do Excel com os dias alterados, as ferias e os pedidos feitos na app. Correr este script apagava isso tudo do data.js.
Fica so como referencia (o Terminal usa a mesma leitura do Excel, em funcionarias/fhorarios.py). Para forcar: --forcar.
"""
import datetime, json, re, sys
import openpyxl

if "--forcar" not in sys.argv:
    sys.exit("OBSOLETO: usar o Terminal de Dados > Apps > App de horarios (Importar Excel + Publicar).")

XLSX = "horas colaboradoras.xlsx"
CICLO_INICIO = "2026-11-02"  # segunda-feira da "1ª semana"  <-- ajustar se necessario
DIAS = ["seg", "ter", "qua", "qui", "sex", "sab", "dom"]


def hhmm(v):
    if isinstance(v, datetime.time):
        return f"{v.hour:02d}:{v.minute:02d}"
    if isinstance(v, (int, float)):  # ex.: 9 -> 09:00
        h = int(v)
        m = round((v - h) * 60)
        return f"{h:02d}:{m:02d}"
    return None


def norm(s):
    return re.sub(r"\s+", " ", str(s)).strip()


wb = openpyxl.load_workbook(XLSX)
pessoas = {}  # nome -> {id,nome,loja}
semanas = [dict() for _ in range(4)]

for ws in wb:
    # linhas de cabecalho de semana
    headers = []
    for row in range(1, ws.max_row + 1):
        a = ws.cell(row, 1).value
        m = re.match(r"(\d)ª semana", str(a or ""))
        if m:
            headers.append((int(m.group(1)) - 1, row))
    for wk, r in headers:
        # colunas com o rotulo 'seg' na primeira linha de dados (r+2)
        for d in range(1, ws.max_column + 1):
            if str(ws.cell(r + 2, d).value or "").strip() != "seg":
                continue
            nome = ws.cell(r, d).value
            if not nome:
                continue
            nome = norm(nome)
            loja1 = norm(ws.cell(r, d + 1).value or "")
            # segunda loja (turno repartido noutra loja): cabecalho em d+3
            loja2c = ws.cell(r, d + 3).value
            loja2 = norm(loja2c) if loja2c and not str(loja2c).startswith("hr") else None
            if nome not in pessoas:
                pessoas[nome] = {"id": len(pessoas), "nome": nome, "loja": loja1}
            pid = pessoas[nome]["id"]
            dias = []
            for i in range(7):
                rr = r + 2 + i
                assert str(ws.cell(rr, d).value).strip() == DIAS[i], (ws.title, rr)
                c1 = ws.cell(rr, d + 1).value
                if isinstance(c1, str):
                    t = "e" if "ENCERR" in c1.upper() else "f"
                    dias.append({"t": t})
                    continue
                segs = []
                for (ci, co, loja) in ((d + 1, d + 2, loja1), (d + 3, d + 4, loja2 or loja1)):
                    a, b = hhmm(ws.cell(rr, ci).value), hhmm(ws.cell(rr, co).value)
                    if a and b:
                        segs.append([a, b, loja])
                dias.append({"t": "w", "s": segs} if segs else {"t": "f"})
            semanas[wk][pid] = dias

out = {
    "ciclo": {"inicio": CICLO_INICIO, "semanas": 4},
    "pessoas": sorted(pessoas.values(), key=lambda p: p["id"]),
    "semanas": [{str(k): v for k, v in w.items()} for w in semanas],
}
with open("data.js", "w", encoding="utf-8") as f:
    f.write("window.DATA = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
print("OK:", len(pessoas), "colaboradoras;", [len(w) for w in semanas], "blocos por semana")
for p in out["pessoas"]:
    print(" ", p["id"], p["nome"], "-", p["loja"])
