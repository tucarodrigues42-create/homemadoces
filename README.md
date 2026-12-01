# HOMEMADE Confeitaria · landing page

One-page estática (HTML + CSS, sem framework) para a HOMEMADE, em Arapiraca–AL.

- `index.html`: versão com a seção Natal 2026
- `sem-natal.html`: mesma página sem os produtos de Natal
- `DESIGN.md`: cores, tipografia e componentes

As páginas são geradas a partir de `build/index.template.html` e do cardápio em `build/produtos.py`:

```
python3 build/build.py
```

Textos entre colchetes, como `[DEPOIMENTO REAL DE CLIENTE 1]`, são espaços reservados para dados reais que ainda faltam.

## Google Analytics (GA4)

Ligado com o ID `G-6GX8VVTJR5`. Para trocar, mude o ID de medição em `GA4_ID` no `build/build.py` (ex.: `GA4_ID = "G-ABC123"`) e rode o build. Cada clique em botão de pedido envia o evento `clique_pedido` com `canal` (instadelivery, ifood, whatsapp), `local` e, nos cards, `produto`. No GA4, marque `clique_pedido` como evento-chave.

## Página 404 e segurança

- `404.html` é gerada de `build/404.template.html`.
- Os cabeçalhos de segurança ficam no `vercel.json`. O CSP só aceita o script embutido do `<head>` pelo hash; se ele mudar, o build para e mostra o hash novo.
