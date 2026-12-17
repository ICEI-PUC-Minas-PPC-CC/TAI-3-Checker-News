# Checker News

**Trabalho Acadêmico Integrado III** · Ciência da Computação · PUC Minas, Poços de Caldas · 2026/2

O Checker News reúne matérias relacionadas a um assunto para que o leitor compare datas, fontes e contexto antes de compartilhar. O aplicativo não determina a veracidade de uma afirmação pela quantidade de resultados.

## Guia de leitura

| Etapa | Documentação |
|---|---|
| 1 · Problema e proposta | [Documento de Contexto](Documento%20de%20Contexto.md) · [Especificação do Projeto](Especificação%20do%20Projeto.md) |
| 2 · Custos e receita | [Plano de Negócios](Plano%20de%20Negócios.md) |
| 3 · Produto | [Projeto de Interface](Projeto%20de%20Interface.md) · [Arquitetura do Sistema](Arquitetura%20do%20Sistema.md) · [Template, contribuições e Kanban](Template.md) |
| 3 · Estratégia | [Balanced Scorecard](Etapa_3/planilhas/Balanced_Scorecard_Checker_News.xlsx) · [SWOT](Etapa_3/docs/Analise_SWOT_Checker_News.md) · [Fluxo de Caixa](Etapa_3/planilhas/Fluxo_de_Caixa_Checker_News.xlsx) · [Comparação mensal](Planejamento.md) |

## Equipe

Angelo Henrique Assalim, Davi Teixeira Neofiti, Rafael Medeiros Ferreira, Vinícius Augusto, Otávio Bruno Barbosa de Oliveira e João Pedro Mariano.

## Implementação e testes

A partir da raiz, com Node.js 22.12 ou posterior, execute `node --test testes.mjs`. Os oito testes iniciam um servidor local e usam respostas controladas para verificar o cliente, os erros de consulta e a remoção de duplicatas. Não são necessárias credenciais para esses testes.

O [servidor de desenvolvimento](servidor.mjs) escuta em 127.0.0.1 na porta 3000. Configure GNEWS_KEY apenas no ambiente do servidor e execute `node servidor.mjs`. Para consultar, acesse `http://127.0.0.1:3000/api/noticias?q=educacao`. Não exponha a porta diretamente na internet.

### Aplicativo Expo

1. Extraia o [pacote da equipe](Etapa_3/projeto-checker-news.zip). A revisão de busca está versionada separadamente para permitir comparação com o pacote.
2. Copie [newsApi.js](newsApi.js) para src/servicos e [ResultScreen.js](ResultScreen.js) para src/paginas na pasta extraída, substituindo as cópias anteriores.
3. Configure o Firebase Authentication com e-mail e senha, um projeto Firestore de teste e as regras de firestore.rules. Revise a configuração pública do seu projeto antes de iniciar.
4. O cliente utiliza o endereço Render original por padrão. Para testar outro servidor, defina EXPO_PUBLIC_BACKEND_URL no .env do aplicativo. No emulador Android o endereço local do computador é http://10.0.2.2:3000.
5. Na pasta que contém package.json, rode `npm install` e `npx expo start --clear`. Verifique o cadastro, a pesquisa de um assunto público, a abertura da fonte, o histórico e a saída da conta.

## Leitura dos resultados

A planilha Lean detalha a operação acadêmica. O Plano de Negócios compara essa base com o cenário ideal remunerado. Os 7 interessados entre 30 participantes representam intenção de pagamento. O cenário de 45 assinantes no mês 12 é uma projeção.

As versões anteriores do plano e da especificação sem extensão são registros históricos. Os arquivos Markdown vinculados na tabela são as referências atuais.
