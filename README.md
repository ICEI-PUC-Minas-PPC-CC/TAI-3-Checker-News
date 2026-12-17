# Checker News

Trabalho Acadêmico Integrado III · Ciência da Computação · PUC Minas, Poços de Caldas · 2026/2

O Checker News ajuda quem recebeu uma notícia pelo celular a conferir de onde ela veio. A pessoa pesquisa o assunto, compara a data e o veículo de cada matéria e abre o texto original. Quando várias publicações repetem a mesma notícia, o aplicativo mostra quantas fontes diferentes apareceram.

## Entregas

| Etapa | Documentos |
|---|---|
| 1 · Contexto e requisitos | [Documento de Contexto](Documento%20de%20Contexto.md) com Lean Canvas, missão, visão e valores · [Especificação do Projeto](Especificação%20do%20Projeto.md) |
| 2 · Modelo de negócio | [Plano de Negócios](Plano%20de%20Negócios.md) · [Cenários Lean e ideal](Planejamento.md) |
| 3 · Aplicativo | [Projeto de Interface](Projeto%20de%20Interface.md) · [Template](Template.md) · [Arquitetura do Sistema](Arquitetura%20do%20Sistema.md) · [Testes](Etapa_3/docs/Auditoria_Documentacao.md) |
| 3 · Planejamento | [Balanced Scorecard](Etapa_3/planilhas/Balanced_Scorecard_Checker_News.xlsx) · [SWOT](Etapa_3/docs/Analise_SWOT_Checker_News.md) · [Fluxo de caixa Lean](Etapa_3/planilhas/Fluxo_de_Caixa_Checker_News.xlsx) · [Viabilidade](Etapa_3/docs/Viabilidade_Economica_Checker_News.md) |

## Equipe

Angelo Henrique Assalim, Davi Teixeira Neofiti, Rafael Medeiros Ferreira, Vinícius Augusto, Otávio Bruno Barbosa de Oliveira e João Pedro Mariano.

[Kanban no GitHub](https://github.com/orgs/ICEI-PUC-Minas-PPC-CC/projects/271) · [Contribuições e tarefas](Etapa_3/docs/Kanban_Etapa_3.md) · [Índice da Etapa 3](Etapa_3/README.md)

## Como testar a busca

Com Node.js 22.12 ou posterior, rode o comando abaixo na pasta principal. Os oito testes usam um servidor local com respostas simuladas do provedor de notícias. Para essa parte, você não precisa de conta ou chave de API.

```sh
node --test testes.mjs
```

Para consultar o serviço real, configure `GNEWS_KEY` no ambiente do servidor e execute `node servidor.mjs`. A consulta de exemplo é `http://127.0.0.1:3000/api/noticias?q=educacao`.

## Aplicativo Expo

O [ZIP de dezembro](Etapa_3/projeto-checker-news.zip) guarda a versão das capturas de tela. Para montar o app com a busca atualizada, use o script abaixo. Com Python 3.10 ou superior, execute na raiz do repositório os comandos abaixo. No Windows, também é possível usar `py` no lugar de `python`.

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

As planilhas da Etapa 3 são a base da simulação Lean. Para gerar as versões atualizadas, volte à raiz e execute em um ambiente Python com suporte a pip.

```sh
python -m pip install "openpyxl>=3.1,<4"
python gerar_planilhas.py
```

O [gerador](gerar_planilhas.py) salva dois arquivos Excel em `planilhas_revisadas`. Ao abrir, o Excel ou o LibreOffice recalcula as fórmulas. O BSC informa a frequência dos 12 indicadores. Na aba Ideal do fluxo de caixa, a demanda é a mesma do Lean, com custos de equipe e infraestrutura adicionais. A aba Resumo mostra o efeito sobre o saldo anual. Preserve a pasta de saída antes de gerar uma nova edição.

Os arquivos sem extensão na raiz preservam as primeiras versões do plano e da especificação. Os links da tabela abrem os documentos atualizados.
