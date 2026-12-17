# Template de interface

A pesquisa é a primeira coisa que o usuário vê depois de entrar. O botão **Buscar fontes** fica logo abaixo do campo. Deixamos o histórico e a página Sobre em segundo plano para a pessoa conseguir fazer a primeira busca sem passar por um menu.

## Padrão visual

![Tela inicial da versão de 16 de dezembro](Etapa_3/Telas/Pagina%20Inicial.jpeg)

| Elemento | Como aparece no aplicativo |
|---|---|
| Cabeçalho | Azul `#2563EB`, título branco em negrito, tamanho 18. Altura mínima de 56. |
| Fundo | Cinza claro `#F5F7FA` para destacar os campos e cartões brancos. |
| Títulos | Cor `#1E293B`. Tamanho 32 na tela inicial e 28 na tela de resultado. |
| Ação principal | Botão azul com texto branco em negrito, tamanho 16. O campo e o botão têm espaçamento interno de 16 e cantos de raio 15. |
| Matéria | Cartão branco com título em negrito de tamanho 16. A data usa tamanho 12 e o link para leitura aparece em azul. |
| Erro na busca | Texto `#991B1B` sobre fundo `#FEE2E2`, com a opção de tentar de novo. |

Usamos a fonte padrão do aparelho. As medidas da tabela correspondem aos valores definidos nos estilos do React Native.

## Componentes

- **SearchBar** recebe o assunto e chama a pesquisa. Na revisão, o campo aceita até 200 caracteres e ganhou um rótulo para leitores de tela.
- **ResultScreen** separa carregamento, falha, lista vazia e resultado com matérias. Quando a busca termina, o leitor vê quantos artigos apareceram e quantas fontes diferentes foram identificadas.
- **ResultCard** organiza título, veículo, data, descrição e o botão **Ler notícia**. Se a data não estiver disponível, o cartão informa isso.

Na primeira versão, três matérias do mesmo veículo podiam aumentar o indicador de credibilidade. Por isso trocamos esse indicador por uma contagem de fontes. Se a busca encontrar três matérias de um jornal e duas de outro, o resultado mostra cinco matérias e duas fontes. Ainda cabe ao leitor abrir os textos e conferir o que cada um diz.

A imagem registra a versão anterior, com o botão **Verificar**. O [script de montagem](preparar_app.py) aplica o novo rótulo e incorpora a [tela de resultado revisada](ResultScreen.js).

[Fluxos e telas](Projeto%20de%20Interface.md) · [Equipe e acompanhamento](Etapa_3/docs/Kanban_Etapa_3.md) · [Início](README.md)
