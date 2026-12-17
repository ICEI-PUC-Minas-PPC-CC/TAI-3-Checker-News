"""Gera cópias das planilhas com frequência dos indicadores e cenário ideal."""

from openpyxl import load_workbook
from openpyxl.workbook.properties import CalcProperties
from openpyxl.utils import get_column_letter as L
from copy import copy
from pathlib import Path
from tempfile import TemporaryDirectory


def gerar():
    raiz = Path(__file__).resolve().parent
    base = raiz / "Etapa_3" / "planilhas"
    destino = raiz / "planilhas_revisadas"
    if destino.exists():
        raise FileExistsError(
            "Guarde ou renomeie planilhas_revisadas antes de gerar outra versão."
        )
    with TemporaryDirectory(dir=raiz) as temp:
        b = base / "Balanced_Scorecard_Checker_News.xlsx"
        f = base / "Fluxo_de_Caixa_Checker_News.xlsx"
        atualizar_bsc(b, Path(temp) / b.name)
        atualizar_caixa(f, Path(temp) / f.name)
        Path(temp).rename(destino)
    print(
        f"Abra os arquivos no Excel ou no LibreOffice para recalcular as fórmulas em {destino}"
    )


def atualizar_bsc(b, saida):
    w = load_workbook(b)
    s = w.worksheets[0]
    s.column_dimensions["M"].width = 19
    for i in range(6, 19):
        c = s["M" + str(i)]
        c._style = copy(s["J" + str(i)]._style)
        c.value = (
            "Frequência" if i == 6 else "Semanal" if i in [13, 14, 15] else "Mensal"
        )
    s.print_area = "A1:M20"
    s["C12"] = "Ampliar participação Premium"
    s["D12"] = "Pagantes / usuários ativos × 100"
    w.worksheets[1][
        "A12"
    ] = "Base financeira na planilha Fluxo_de_Caixa_Checker_News.xlsx"
    w.calculation = CalcProperties(calcMode="auto", fullCalcOnLoad=True)
    w.save(saida)


def atualizar_caixa(f, saida):
    w = load_workbook(f)
    p, s, r, t = w.worksheets
    p["A30"] = "Plano de Negócios"
    p["B30"] = "Plano de Negócios.md"
    p["B30"].hyperlink = None
    p["D30"] = (
        "Comparação entre a simulação acadêmica e a operação com equipe remunerada."
    )
    p["A29"] = "Firebase"
    p["B29"] = "https://firebase.google.com/pricing"
    p["B29"].hyperlink = p["B29"].value
    p["D29"] = "Verificar cotas do Firestore antes de contratar."
    for i, (a, v) in enumerate(
        [
            ("Equipe parcial", 3000),
            ("Servidor", 150),
            ("Banco de dados", 80),
            ("Contabilidade", 300),
            ("Divulgação adicional", 250),
            ("Equipamento inicial", 1800),
            ("Reserva fiscal ideal", 0.155),
        ],
        32,
    ):
        for col, z in enumerate(
            [
                a,
                v,
                (
                    "Estimativa mensal"
                    if i < 37
                    else "Desembolso único" if i == 37 else "Teste de sensibilidade"
                ),
            ],
            1,
        ):
            c = p.cell(i, col)
            c._style = copy(p.cell(8 if i == 38 else 11, col)._style)
            c.value = z
    p["A31"] = "CENÁRIO IDEAL"
    p.print_area = "A1:M38"
    d = w.copy_worksheet(s)
    d.title = "Ideal"
    d["A1"] = "CHECKER NEWS | OPERAÇÃO IDEAL"
    d["A3"] = (
        "Mesma demanda do Lean. Custos adicionais e reserva fiscal nas linhas 32 a 38 de Premissas."
    )
    d["A20"] = "Equipe, contabilidade e outros"
    d["A5"] = "Fase comercial"
    d["A33"] = (
        "O déficit mede a necessidade de financiamento. O aporte do pitch não foi lançado como receita."
    )
    # A demanda é comum aos cenários. Somente custos, aporte e reserva fiscal mudam.
    for sh in [s, d]:
        for j, name in [
            (35, "Saldo inicial do mês"),
            (36, "Equilíbrio mensal (pagantes)"),
            (37, "Retorno sobre desembolso inicial"),
        ]:
            sh.cell(j, 1)._style = copy(s["A7"]._style)
            sh.cell(j, 1).value = name
        for k in range(2, 14):
            a = L(k)
            if sh == d:
                for i, v in {6: 6, 7: 7, 12: 12, 19: 19}.items():
                    d[a + str(i)] = f"='Fluxo de Caixa'!{a}{v}"
                for i, v in {
                    15: "Premissas!$B$33",
                    16: "Premissas!$B$34",
                    18: f"'Fluxo de Caixa'!{a}18+Premissas!$B$36",
                    20: f"'Fluxo de Caixa'!{a}20+Premissas!$B$32+Premissas!$B$35",
                    23: f"{a}11*Premissas!$B$38",
                    27: "Premissas!$B$37" if k == 2 else "0",
                }.items():
                    d[a + str(i)] = "=" + v
            for i in (35, 36, 37):
                sh[a + str(i)]._style = copy(s[a + "29"]._style)
            sh[a + "35"] = 0 if k == 2 else "=" + L(k - 1) + "29"
            # Margem por assinante após taxas, reserva fiscal e custo de utilização.
            tax = 38 if sh == d else 8
            m = f"{a}10*(1-Premissas!$B$6-Premissas!$B${tax})-Premissas!$B$7-Premissas!$B$10*Premissas!$B$11"
            sh[a + "36"] = (
                f'=IF({m}<=0,"Inviável",ROUNDUP((SUM({a}15:{a}16)+SUM({a}18:{a}20)+{a}6*Premissas!$B$9*Premissas!$B$11-{a}12)/({m}),0))'
            )
            sh[a + "36"].number_format = "0"
            sh[a + "37"] = f'=IF($B$27>0,{a}29/$B$27,"Sem aporte")'
            sh[a + "37"].number_format = "0.0%"
        sh.print_area = "A1:M37"
        sh.freeze_panes = "B6"
    r["B16"] = "='Fluxo de Caixa'!M36"
    for i, (a, v) in enumerate(
        [
            ("Ideal • receita anual", "SUM(Ideal!B13:M13)"),
            ("Ideal • saídas com investimento", "SUM(Ideal!B24:M24)+Ideal!B27"),
            ("Ideal • caixa ao fim do ano", "Ideal!M29"),
            ("Ideal • equilíbrio no mês 12", "Ideal!M36"),
        ],
        37,
    ):
        for j, z in enumerate([a, "=" + v], 1):
            r.cell(i, j)._style = copy(r.cell(10 if i < 40 else 16, j)._style)
            r.cell(i, j).value = z
    r.print_area = "A1:M40"
    w.calculation = CalcProperties(calcMode="auto", fullCalcOnLoad=True)
    w.save(saida)


if __name__ == "__main__":
    gerar()
