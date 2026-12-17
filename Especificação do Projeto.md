# Especificação do Projeto · Checker News

O leitor pesquisa um assunto e decide se as matérias encontradas se referem à mesma afirmação. O administrador tem as ações adicionais de remoção do histórico local na versão original. O sistema não autentica uma notícia pela frequência de publicação.

## Requisitos e critérios de aceite

| ID | Comportamento | Evidência ou teste esperado |
|---|---|---|
| RF01 | Inserir assunto na tela inicial | Espaços em branco não iniciam consulta. A revisão limita a entrada a 200 caracteres. |
| RF02 | Pesquisar com um toque | A tela exibe carregamento enquanto aguarda o serviço. |
| RF03 | Consultar o serviço de notícias | Acentos e símbolos devem chegar sem alteração. A revisão descarta duplicatas por URL. |
| RF04 | Apresentar o resultado | Separar retorno vazio de falha de rede. A busca por palavras não autoriza veredito de verdadeiro ou falso. |
| RF05 | Permitir conferir a fonte | Mostrar título, data, veículo e acesso à publicação disponível. |
| RF06 | Navegar entre início, resultado, histórico e sobre | Voltar à tela anterior sem precisar autenticar novamente. |
| RF07 | Cadastrar, entrar e sair | O perfil inicial é usuario. O cliente não concede privilégios. |
| RF08 | Recuperar consultas | Guardar até 20 termos distintos por UID no dispositivo. Uma repetição move o termo para o início. |

## Qualidade e testes

| ID | Critério | Verificação |
|---|---|---|
| RNF01 | Uso sem instrução verbal | Medir conclusão sem ajuda em nova rodada com leitores. |
| RNF02 | Tempo de resposta | Meta de p95 até 30 segundos. Medir em rede móvel e Wi-Fi separadamente. |
| RNF03 | Clareza | Distinguir ausência de matérias, erro e resultado disponível. |
| RNF04 | Responsabilidade | Conferir se a mensagem de limite continua visível com várias fontes. |
| RNF05 | Privacidade | Duas contas no mesmo aparelho não devem listar pesquisas uma da outra. Testar regras em ambiente isolado. |

## Limites

O envio de URLs para extração do texto, a checagem semântica por IA, o bot de WhatsApp e a cobrança de assinaturas pertencem ao planejamento. O MVP recebe termos de pesquisa. Um resultado irrelevante pode compartilhar palavras com a alegação original.

[Interface](Projeto%20de%20Interface.md) · [Arquitetura](Arquitetura%20do%20Sistema.md)
