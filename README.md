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

[Kanban do projeto](https://github.com/orgs/ICEI-PUC-Minas-PPC-CC/projects/271) · [Contribuições individuais](Template.md)

## Equipe

Angelo Henrique Assalim, Davi Teixeira Neofiti, Rafael Medeiros Ferreira, Vinícius Augusto, Otávio Bruno Barbosa de Oliveira e João Pedro Mariano.

## Implementação e testes

A partir da raiz, com Node.js 22.12 ou posterior, execute `node --test testes.mjs`. Os oito testes iniciam um servidor local e usam respostas controladas para verificar o cliente, os erros de consulta e a remoção de duplicatas. Não são necessárias credenciais para esses testes.

O [servidor de desenvolvimento](servidor.mjs) escuta em 127.0.0.1 na porta 3000. Configure GNEWS_KEY apenas no ambiente do servidor e execute `node servidor.mjs`. Para consultar, acesse `http://127.0.0.1:3000/api/noticias?q=educacao`. Não exponha a porta diretamente na internet.

### Aplicativo Expo

O [pacote da equipe](Etapa_3/projeto-checker-news.zip) preserva a versão original. Com Python 3.10 ou superior, execute na raiz do repositório os comandos abaixo. No Windows, também é possível usar `py` no lugar de `python`.

```sh
python preparar_app.py
cd app
npm install
```

O [script de montagem](preparar_app.py) cria uma pasta nova e aplica [o cliente de busca](newsApi.js) e [a tela de resultado](ResultScreen.js). Para preservar alterações existentes, use outro destino caso a pasta app já exista, por exemplo `python preparar_app.py app-revisao`.

1. Copie o arquivo .env.example da pasta gerada para .env na mesma pasta e preencha a configuração pública do Firebase. Consulte FIREBASE_SETUP.md para configurar autenticação por e-mail e as regras do Firestore em ambiente de teste.
2. O cliente utiliza o endereço Render original por padrão. Para testar outro servidor, ajuste EXPO_PUBLIC_BACKEND_URL. No emulador Android o endereço local do computador é http://10.0.2.2:3000. Mantenha GNEWS_KEY exclusivamente no servidor.
3. Dentro da pasta gerada, execute `npx expo start --clear`. Confira cadastro, pesquisa, abertura da fonte, histórico e saída da conta. Para gerar o bundle, use `npx expo export --platform android`.

## Planilhas revisadas

As planilhas da Etapa 3 são a base histórica. Para gerar as versões atualizadas, volte à raiz e execute em um ambiente Python com suporte a pip.

```sh
python -m pip install "openpyxl>=3.1,<4"
python gerar_planilhas.py
```

O [gerador](gerar_planilhas.py) salva dois arquivos Excel em `planilhas_revisadas`. Ao abrir, o Excel ou o LibreOffice recalcula as fórmulas. O BSC informa a frequência dos 12 indicadores. Na aba Ideal do fluxo de caixa, a demanda é a mesma do Lean, com custos de equipe e infraestrutura adicionais. A aba Resumo mostra o efeito sobre o saldo anual. Preserve a pasta de saída antes de gerar uma nova edição.

## Leitura dos resultados

A planilha Lean detalha a operação acadêmica. O Plano de Negócios compara essa base com o cenário ideal remunerado. Os 7 interessados entre 30 participantes representam intenção de pagamento. O cenário de 45 assinantes no mês 12 é uma projeção.

As versões anteriores do plano e da especificação sem extensão são registros históricos. Os arquivos Markdown vinculados na tabela são as referências atuais.
