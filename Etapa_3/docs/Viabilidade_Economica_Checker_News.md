# Viabilidade econômica do Checker News

A pergunta que orientou a simulação foi se a assinatura de R$ 12,90 conseguiria cobrir as consultas gratuitas. O resultado depende do custo de cada busca e de quantas pessoas continuam pagando. Na consulta com 30 participantes, sete demonstraram interesse. Usamos essa informação como sinal para investigar o preço, sem contabilizar vendas.

## Como montamos o cenário Lean

Consideramos uma consulta por mês para cada usuário gratuito e oito por assinante. Cada busca custa R$ 0,25 na simulação. Por pagamento, descontamos 4,5% mais R$ 0,25 e reservamos 6% da receita para tributos. São premissas do exercício, sem contratação de serviços.

O grupo usa equipamentos próprios e desenvolve o aplicativo durante a disciplina. A projeção inicial considera hospedagem e banco dentro das franquias gratuitas. A planilha original cita Cloudflare e Supabase como referências de orçamento. No aplicativo, o cliente aponta para o Render e usa Firebase para autenticação e perfis.

O domínio entra como despesa de R$ 40 no primeiro mês. A divulgação começa no quinto mês e chega a R$ 50 no último. Nos quatro meses finais somamos R$ 5 por mês para outros serviços.

## Fluxo de caixa projetado

| Mês | Pagantes | Entradas projetadas | Saídas projetadas | Saldo mensal | Saldo acumulado |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nov/26 | 0 | R$ 0,00 | R$ 46,25 | (R$ 46,25) | (R$ 46,25) |
| Dez/26 | 0 | R$ 0,00 | R$ 10,00 | (R$ 10,00) | (R$ 56,25) |
| Jan/27 | 0 | R$ 0,00 | R$ 17,50 | (R$ 17,50) | (R$ 73,75) |
| Fev/27 | 0 | R$ 0,00 | R$ 25,00 | (R$ 25,00) | (R$ 98,75) |
| Mar/27 | 5 | R$ 64,50 | R$ 68,02 | (R$ 3,52) | (R$ 102,27) |
| Abr/27 | 8 | R$ 103,20 | R$ 93,84 | R$ 9,36 | (R$ 92,91) |
| Mai/27 | 12 | R$ 154,80 | R$ 128,25 | R$ 26,55 | (R$ 66,36) |
| Jun/27 | 16 | R$ 206,40 | R$ 167,67 | R$ 38,73 | (R$ 27,63) |
| Jul/27 | 22 | R$ 283,80 | R$ 224,30 | R$ 59,50 | R$ 31,87 |
| Ago/27 | 29 | R$ 374,10 | R$ 287,03 | R$ 87,07 | R$ 118,94 |
| Set/27 | 37 | R$ 477,30 | R$ 358,37 | R$ 118,93 | R$ 237,87 |
| Out/27 | 45 | R$ 580,50 | R$ 429,70 | R$ 150,80 | R$ 388,67 |

*Totais projetados (calculados com os valores integrais das fórmulas, antes da apresentação com duas casas decimais):* **R$ 2.244,60** de entradas; **R$ 1.855,93** de saídas; **R$ 388,67** de saldo acumulado. Maior déficit de caixa: **R$ 102,27**. O saldo mensal passa a positivo em abril/2027 (mês 6) e o acumulado em julho/2027 (mês 9).

## Quantas assinaturas cobrem os custos?

No mês 12, as 850 consultas gratuitas custam R$ 212,50. Com mais R$ 50 de divulgação e R$ 5 em outros gastos, precisamos cobrir R$ 267,50.

Cada assinatura deixa R$ 9,2955 depois do custo de oito buscas, das taxas de pagamento e da reserva tributária. Com 28 assinantes, sobram R$ 260,27 para cobrir esses gastos. Com 29, o valor chega a R$ 269,57. Por isso o equilíbrio desse mês ocorre com **29 assinantes**.

## O que muda com uma equipe remunerada?

No cenário ideal, mantivemos o mesmo número de usuários para observar o efeito dos custos. O investimento inicial é de R$ 1.800 e a despesa adicional é de R$ 3.780 por mês. A reserva fiscal sobe para 15,5%. O caixa termina o ano com déficit de R$ 46.984,57.

Mesmo no cenário Lean, uma alta de R$ 0,25 para R$ 0,40 por consulta deixa o saldo anual negativo. O custo por busca é o primeiro dado que precisaríamos medir para saber se a assinatura se sustenta.

[Planilha Lean](../planilhas/Fluxo_de_Caixa_Checker_News.xlsx) · [Comparação mês a mês](../../Planejamento.md) · [Plano de Negócios](../../Plano%20de%20Negócios.md)
