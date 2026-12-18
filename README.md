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
2. **`dashboard.html`** — dashboard interativo, estilo BI (sidebar, filtro por mês,
   tema claro/escuro), gerado automaticamente por `processar_vendas.py` a partir do
   template `dashboard_template.html`. Clicar em qualquer barra, ponto do gráfico de
   mês ou categoria líder aplica um filtro cruzado em todo o painel — KPIs, gráficos
   e a tabela de top produtos recalculam juntos, como um cross-filter de Power BI.
3. **`generate_sample_data.py`** — gera os dados fictícios de exemplo usados aqui
   (não é necessário rodar de novo, já incluído em `vendas_bruto.csv`).

## Como rodar

```bash
pip install -r requirements.txt
python processar_vendas.py
```

Depois é só abrir `dashboard.html` no navegador. Ele já vem com os dados
embutidos (não depende de servidor local) — se você mudar `vendas_bruto.csv`
e rodar o script de novo, o dashboard é regenerado automaticamente a partir
do template, sempre com os dados atualizados.

## Stack

Python, pandas, openpyxl. Dashboard em HTML/CSS/JS puro (sem dependências,
sem build step) — na identidade visual da Argúcia, com uma cor de destaque e o resto em cinza.

## Como usar isso no perfil freelancer

- Print (ou GIF clicando pra filtrar) do `dashboard.html` em modo claro e escuro,
  e das abas do Excel, como imagens de portfólio.
- Descrição sugerida pra proposta: *"Automatizo limpeza de planilhas de vendas
  bagunçadas e gero relatórios executivos + dashboard interativo (estilo Power BI),
  prontos em minutos."*

## Identidade visual e contato

As telas seguem o design system da **Argúcia Dados e Decisões**: latão como única cor de
destaque, fonte Inter e o logo da marca. O tema claro é o padrão; o botão no topo troca para o
escuro, e o outro botão volta ao portfólio no site.

- Site: <https://arguciadados.com.br>
- WhatsApp: [(54) 99115-6533](https://wa.me/5554991156533)
- E-mail: <contato@arguciadados.com.br>
- LinkedIn: <https://linkedin.com/in/marlonssv>
- GitHub: <https://github.com/Mssvargas>
