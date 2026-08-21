# Automação de Vendas + Dashboard

Pega uma planilha de vendas "suja" (do jeito que qualquer sistema de PDV, e-commerce
ou WhatsApp Business exporta na vida real) e transforma em relatório executivo e
dashboard visual — sem trabalho manual.

## O problema que isso resolve

Todo pequeno lojista/e-commerce tem uma planilha de vendas cheia de:
- datas em formatos diferentes (`15/03/2026`, `2026-03-15`, `15-03-2026`)
- categorias escritas de formas diferentes (`Camisetas`, `camisetas`, `CAMISETA`)
- preços com vírgula em vez de ponto (`R$ 49,90`)
- campos em branco (canal de venda não informado, etc.)

Isso é exatamente o tipo de gig comum em plataformas freelance: *"preciso limpar
minha planilha de vendas e ter um resumo"* ou *"quero um dashboard das minhas vendas"*.

## O que o projeto entrega

1. **`processar_vendas.py`** — lê a planilha crua, normaliza datas/categorias/preços,
   descarta linhas inválidas e gera:
   - `vendas_limpo.csv` — dado tratado
   - `relatorio_vendas.xlsx` — relatório com abas (Resumo, Por Categoria, Por Canal,
     Por Mês, Top Produtos, Por Cidade)
   - `dashboard_data.json` — dados agregados prontos pro dashboard
2. **`dashboard.html`** — dashboard visual (tema claro/escuro) com os principais KPIs.
3. **`generate_sample_data.py`** — gera os dados fictícios de exemplo usados aqui
   (não é necessário rodar de novo, já incluído em `vendas_bruto.csv`).

## Como rodar

```bash
pip install -r requirements.txt
python processar_vendas.py
```

Depois é só abrir `dashboard.html` no navegador.

## Stack

Python, pandas, openpyxl.

## Como usar isso no perfil freelancer

- Print do `dashboard.html` e das abas do Excel como imagens de portfólio.
- Descrição sugerida pra proposta: *"Automatizo limpeza de planilhas de vendas
  bagunçadas e gero relatórios executivos + dashboard visual, prontos em minutos."*
