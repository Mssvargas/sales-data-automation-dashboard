"""
Gera uma planilha de vendas ficticia (estilo 'exportei do meu sistema e ta uma bagunca')
para simular o tipo de arquivo que um cliente pequeno de e-commerce/varejo mandaria.
Inclui sujeiras propositais: espacos extras, formatos de data inconsistentes,
categorias com grafia diferente, e alguns valores faltando.
"""
import csv
import random

random.seed(42)

produtos = [
    ("Camiseta Basica Branca", "Camisetas", 39.90),
    ("Camiseta Estampada", "Camisetas", 49.90),
    ("Calca Jeans Skinny", "Calcas", 129.90),
    ("Calca Jeans Reta", "Calcas", 119.90),
    ("Vestido Floral", "Vestidos", 89.90),
    ("Vestido Longo Festa", "Vestidos", 189.90),
    ("Jaqueta Jeans", "Jaquetas", 159.90),
    ("Moletom Capuz", "Moletons", 99.90),
    ("Shorts Sarja", "Shorts", 59.90),
    ("Tenis Casual Branco", "Calcados", 149.90),
    ("Sandalia Rasteira", "Calcados", 69.90),
    ("Blusa de Frio Trico", "Blusas", 79.90),
]

# grafias inconsistentes de categoria propositalmente (bagunca real de planilha)
cat_variants = {
    "Camisetas": ["Camisetas", "camisetas", "Camiseta"],
    "Calcas": ["Calcas", "Calça", "CALCAS"],
    "Vestidos": ["Vestidos", "vestido"],
    "Jaquetas": ["Jaquetas"],
    "Moletons": ["Moletons", "moletom"],
    "Shorts": ["Shorts"],
    "Calcados": ["Calcados", "Calçados"],
    "Blusas": ["Blusas"],
}

canais = ["Instagram", "Loja Fisica", "WhatsApp", "Site", "Mercado Livre"]
cidades = ["Sao Paulo", "Campinas", "Sorocaba", "Santos", "Ribeirao Preto"]

date_formats = ["%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"]

rows = []
row_id = 1000
for mes in range(1, 8):  # janeiro a julho de 2026
    n_vendas = random.randint(35, 70)
    for _ in range(n_vendas):
        nome, cat, preco = random.choice(produtos)
        cat_grafia = random.choice(cat_variants[cat])
        dia = random.randint(1, 28)
        from datetime import date
        d = date(2026, mes, dia)
        fmt = random.choice(date_formats)
        data_str = d.strftime(fmt)

        qtd = random.choice([1, 1, 1, 2, 2, 3])
        desconto = random.choice([0, 0, 0, 0.1, 0.15, 0.2])
        preco_final = round(preco * qtd * (1 - desconto), 2)

        canal = random.choice(canais)
        cidade = random.choice(cidades)

        # sujeira: as vezes preco vem com virgula, as vezes com espaco extra no nome
        nome_sujo = f" {nome} " if random.random() < 0.15 else nome
        preco_str = str(preco_final).replace(".", ",") if random.random() < 0.3 else str(preco_final)

        # sujeira: alguns registros sem canal informado
        canal_final = canal if random.random() > 0.05 else ""

        rows.append({
            "ID Pedido": row_id,
            "Data": data_str,
            "Produto": nome_sujo,
            "Categoria": cat_grafia,
            "Quantidade": qtd,
            "Valor Total (R$)": preco_str,
            "Canal de Venda": canal_final,
            "Cidade": cidade,
        })
        row_id += 1

out_path = "C:/Users/marlon.vargas/Documents/freelance-portfolio/01-sales-dashboard/vendas_bruto.csv"
with open(out_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Gerado {len(rows)} registros em {out_path}")
