# Arquitetura do Sistema · Checker News

## Componentes

O cliente usa React Native, Expo e JavaScript. App.js mantém a sessão, o perfil e a pilha de navegação. A interface delega autenticação, histórico e busca aos serviços correspondentes.

```mermaid
flowchart TD
  A[Aplicativo Expo] --> B[Firebase Authentication]
  B -->|Identidade| A
  A -->|Perfil por UID| C[Cloud Firestore]
  A -->|Últimas 20 buscas| D[AsyncStorage local]
  A -->|GET /api/noticias| E[Servidor de busca]
  E -->|Consulta em português| F[GNews na versão local]
  E -->|Artigos| A
```

O pacote original aponta para um serviço no Render. O código desse serviço não veio no arquivo enviado. A implementação local em Node.js reproduz o contrato consumido pelo cliente. A integração com GNews é exclusiva dessa implementação documentada. Não há evidência de que o servidor publicado execute esse mesmo código.

## Contrato de busca

Uma requisição GET para `/api/noticias?q=educação` recebe um objeto com a lista `articles`. Cada item tem título, descrição, nome do veículo, data e URL. O servidor local remove fragmentos, elimina URLs repetidas e seleciona links HTTPS. O retorno vazio é uma busca válida. A lista não expressa uma conclusão sobre a alegação.

| HTTP | Tratamento |
|---|---|
| 200 | Exibir lista ou orientar a reformulação |
| 400 | Corrigir termo vazio ou com mais de 200 caracteres |
| 429 | Aguardar liberação de cota |
| 502 | Provedor falhou ou enviou dados inesperados |
| 503 | Configuração do provedor ausente |

O servidor dá até nove segundos ao provedor. O cliente revisado interrompe a espera após 15 segundos. Os testes automatizados usam o servidor HTTP local e respostas controladas, sem consumir a cota do provedor.

## Dados e autorização

O Firebase Authentication valida e-mail e senha. O Firestore guarda nome, e-mail e perfil em usuarios/{uid}. As regras do projeto vinculam acesso ao UID autenticado e limitam a criação ao perfil usuario. A promoção é administrativa. Conferir a implantação das regras no projeto Firebase antes de liberar acesso.

A lista local guarda termo e data por UID. O AsyncStorage também persiste a sessão no código original. Antes de produção, migrar tokens para armazenamento protegido, permitir que cada usuário apague o próprio histórico e testar troca de conta no mesmo aparelho.

## Compliance e segurança

O termo pode revelar dados pessoais e aparecer nos logs de requisições GET. Orientar o usuário a pesquisar palavras-chave públicas. Antes de atendimento comercial, mapear operadores e finalidade, definir base legal e retenção, oferecer acesso e exclusão e configurar a infraestrutura para omitir consultas dos logs. A documentação das medidas não certifica conformidade.

A chave de notícias fica no servidor. Rodar a versão de desenvolvimento em loopback. Para expor o serviço, exigir HTTPS, autenticação, limites de requisição e monitoramento de custos. A chave pública de configuração do cliente Firebase não substitui regras de autorização.

[Requisitos](Especificação%20do%20Projeto.md) · [Referência da LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
