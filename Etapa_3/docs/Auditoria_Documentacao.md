# Conferência das três etapas

Revisão de 17/12/2026, após a [integração do aplicativo e da documentação](https://github.com/ICEI-PUC-Minas-PPC-CC/TAI-3-Checker-News/pull/1).

| Etapa | Referências |
|---|---|
| 1 | [Contexto, Lean Canvas e identidade](../../Documento%20de%20Contexto.md) e [requisitos](../../Especificação%20do%20Projeto.md) |
| 2 | [Plano de Negócios](../../Plano%20de%20Negócios.md) e [comparação mensal](../../Planejamento.md) |
| 3 | [Interface, código, indicadores e fluxo de caixa](../README.md) |

## Testes da busca

Na pasta principal, o comando `node --test testes.mjs` executa oito casos. O servidor atende requisições HTTP locais. Os testes controlam as respostas do provedor para que seja possível repetir inclusive os erros.

| Caso | Resposta conferida |
|---|---|
| Termo em branco ou acima de 200 caracteres | Duas entradas rejeitadas com código 400 |
| Chave ausente | Código 503 |
| Cota de buscas atingida | Código 429 |
| Falha do provedor ou retorno fora do formato | Dois casos com código 502 |
| Pesquisa sem matérias | Código 200 com lista vazia |
| Termo com acento e símbolo, links repetidos e inválidos | Uma única matéria válida na lista final |

Os oito casos passaram. A montagem pelo [script do aplicativo](../../preparar_app.py) também foi conferida com a exportação do pacote Android pelo Expo.

## O que ainda depende de aparelho

A exportação confirma que o aplicativo pode ser empacotado. Para avaliar o uso no celular, ainda precisamos conferir a entrada com uma conta de teste, a separação dos históricos ao trocar de usuário e a abertura de uma notícia real. Também vale repetir a busca sem internet para observar a mensagem que o leitor recebe.

[Casos de uso e critérios de aceite](../../Especificação%20do%20Projeto.md) · [Kanban](Kanban_Etapa_3.md)
