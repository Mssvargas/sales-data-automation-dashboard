"""
Automacao de limpeza e analise de vendas.

Le uma planilha de vendas 'crua' (exportada de qualquer sistema, com as
inconsistencias tipicas: datas em formatos diferentes, categorias com grafia
inconsistente, precos com virgula, campos em branco) e gera:

  1. vendas_limpo.csv       -> dado tratado, pronto pra qualquer analise
  2. relatorio_vendas.xlsx  -> relatorio executivo com abas prontas (Resumo,
                                Por Categoria, Por Canal, Por Mes, Top Produtos)
  3. dashboard_data.json    -> dados agregados prontos pro dashboard visual

Uso: python processar_vendas.py
"""
import json
import re
import pandas as pd

ENTRADA = "vendas_bruto.csv"
SAIDA_CSV = "vendas_limpo.csv"
SAIDA_XLSX = "relatorio_vendas.xlsx"
SAIDA_JSON = "dashboard_data.json"

# mapa pra normalizar grafias inconsistentes de categoria
NORMALIZAR_CATEGORIA = {
    "camisetas": "Camisetas",
    "camiseta": "Camisetas",
    "calcas": "Calças",
    "calça": "Calças",
    "vestidos": "Vestidos",
    "vestido": "Vestidos",
    "jaquetas": "Jaquetas",
    "moletons": "Moletons",
    "moletom": "Moletons",
    "shorts": "Shorts",
    "calcados": "Calçados",
    "calçados": "Calçados",
    "blusas": "Blusas",
}


def limpar_preco(valor):
    if pd.isna(valor):
        return None
    s = str(valor).strip().replace("R$", "").strip()
    s = s.replace(",", ".")
    try:
        return round(float(s), 2)
    except ValueError:
        return None


def limpar_data(valor):
    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"):
        try:
            return pd.to_datetime(valor, format=fmt)
        except (ValueError, TypeError):
            continue
    return pd.to_datetime(valor, errors="coerce")


def main():
    df = pd.read_csv(ENTRADA, dtype=str)

    df["Produto"] = df["Produto"].str.strip()
    df["Categoria"] = (
        df["Categoria"].str.strip().str.lower().map(NORMALIZAR_CATEGORIA).fillna(df["Categoria"])
    )
    df["Canal de Venda"] = df["Canal de Venda"].str.strip().replace("", "Não informado").fillna("Não informado")
    df["Quantidade"] = pd.to_numeric(df["Quantidade"], errors="coerce").fillna(1).astype(int)
    df["Valor Total (R$)"] = df["Valor Total (R$)"].apply(limpar_preco)
    df["Data"] = df["Data"].apply(limpar_data)

    antes = len(df)
    df = df.dropna(subset=["Valor Total (R$)", "Data"])
    removidos = antes - len(df)

    df["Mes"] = df["Data"].dt.to_period("M").astype(str)
    df = df.sort_values("Data")

    df.to_csv(SAIDA_CSV, index=False, encoding="utf-8")

    # --- agregacoes ---
    receita_total = round(df["Valor Total (R$)"].sum(), 2)
    pedidos_total = len(df)
    ticket_medio = round(receita_total / pedidos_total, 2)

    por_categoria = (
        df.groupby("Categoria")["Valor Total (R$)"].sum().sort_values(ascending=False).round(2)
    )
    por_canal = (
        df.groupby("Canal de Venda")["Valor Total (R$)"].sum().sort_values(ascending=False).round(2)
    )
    por_mes = df.groupby("Mes")["Valor Total (R$)"].sum().round(2)
    top_produtos = (
        df.groupby("Produto")["Valor Total (R$)"].sum().sort_values(ascending=False).head(10).round(2)
    )
    por_cidade = df.groupby("Cidade")["Valor Total (R$)"].sum().sort_values(ascending=False).round(2)

    resumo = pd.DataFrame(
        {
            "Métrica": ["Receita Total (R$)", "Pedidos", "Ticket Médio (R$)", "Registros Descartados (dados inválidos)"],
            "Valor": [receita_total, pedidos_total, ticket_medio, removidos],
        }
    )

    with pd.ExcelWriter(SAIDA_XLSX, engine="openpyxl") as writer:
        resumo.to_excel(writer, sheet_name="Resumo", index=False)
        por_categoria.reset_index().to_excel(writer, sheet_name="Por Categoria", index=False)
        por_canal.reset_index().to_excel(writer, sheet_name="Por Canal", index=False)
        por_mes.reset_index().to_excel(writer, sheet_name="Por Mês", index=False)
        top_produtos.reset_index().to_excel(writer, sheet_name="Top Produtos", index=False)
        por_cidade.reset_index().to_excel(writer, sheet_name="Por Cidade", index=False)

    dashboard_data = {
        "resumo": {
            "receita_total": receita_total,
            "pedidos_total": pedidos_total,
            "ticket_medio": ticket_medio,
            "registros_descartados": removidos,
        },
        "por_categoria": por_categoria.to_dict(),
        "por_canal": por_canal.to_dict(),
        "por_mes": por_mes.to_dict(),
        "top_produtos": top_produtos.to_dict(),
        "por_cidade": por_cidade.to_dict(),
    }
    with open(SAIDA_JSON, "w", encoding="utf-8") as f:
        json.dump(dashboard_data, f, ensure_ascii=False, indent=2)

    print(f"OK: {pedidos_total} pedidos processados, {removidos} registros inválidos descartados.")
    print(f"Receita total: R$ {receita_total:,.2f}")
    print(f"-> {SAIDA_CSV}")
    print(f"-> {SAIDA_XLSX}")
    print(f"-> {SAIDA_JSON}")


if __name__ == "__main__":
    main()
