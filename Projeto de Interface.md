# Projeto de Interface · Checker News

A pessoa entra ou cria uma conta. Na tela inicial, digita um assunto e abre o resultado. Também pode acessar o histórico e a descrição do aplicativo. O botão de retorno recupera a tela anterior. Sair encerra a sessão.

## Telas implementadas

| Início | Resultado | Histórico | Sobre |
|---|---|---|---|
| ![Campo de consulta e navegação](Etapa_3/Telas/Pagina%20Inicial.jpeg) | ![Lista de matérias e links](Etapa_3/Telas/Pagina%20Resultado.jpeg) | ![Pesquisas recentes](Etapa_3/Telas/Pagina%20Historico.jpeg) | ![Apresentação do projeto](Etapa_3/Telas/Pagina%20Sobre.jpeg) |

As capturas registram a versão de 16/12. A tela de resultado original atribui credibilidade pela quantidade de artigos de uma lista de veículos. Uma mesma agência pode originar várias reproduções. A revisão troca esse rótulo pela contagem de nomes distintos e orienta o leitor a comparar o conteúdo. As imagens preservam a versão anterior para comparação.

## Estados e decisões

| Situação | Retorno esperado | Ação disponível |
|---|---|---|
| Entrada vazia | Aviso para digitar assunto | Corrigir a pesquisa |
| Em andamento | Indicador e mensagem de busca | Aguardar |
| Falha técnica | Explicação visível | Tentar novamente |
| Nenhum artigo | Orientação para simplificar termos | Voltar e reformular |
| Matérias encontradas | Veículo, data, descrição e link | Abrir o texto original |
| Limpeza do histórico | Confirmação antes de apagar | Confirmar ou cancelar |

## Avaliação em dispositivo

Verificar com fonte ampliada, teclado aberto e leitor de tela. Conferir a leitura do campo, a ordem dos botões e o acesso ao último cartão em telas estreitas. Repetir a consulta sem rede e conferir se a interface oferece recuperação. A validação visual dessas condições continua pendente.
