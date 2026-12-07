# Relatório de execução — P0: Comunicados escolares

Zuleica Morais Firmino · TrendsIA · 07/12/2026

**Versão de revisão.** Os testes locais passaram. O contêiner foi implantado no Devel, e a tentativa de conexão ao modelo institucional falhou na validação TLS.

## Problema e público

Equipes gestoras precisam identificar tarefas em comunicados escritos em texto livre. O protótipo organiza cada tarefa em três campos, ação, responsável e prazo. O exemplo usa um comunicado fictício sobre inventário de tablets e orientação aos professores.

## Evolução

- **Básico.** O problema foi delimitado e registrado no GitHub com uma entrada fictícia e a saída esperada. O primeiro fluxo em Python lê texto UTF-8 e formata a resposta em JSON.
- **Intermediário.** O código de revisão inclui um cliente REST configurável e valida os campos da resposta. A chamada real ao Devel ainda precisa ser executada no ambiente autorizado.
- **Avançado.** O notebook executa testes da lógica sem modelo. As tags dos níveis, a integração por pull request e a versão final ainda precisam ser publicadas.

## Decisões técnicas

| Decisão | Alternativa considerada | Motivo |
| --- | --- | --- |
| Receber texto e devolver JSON com três campos | Gerar um resumo corrido | A estrutura permite conferir cada ação contra o texto e facilita revisão humana. |
| Usar um LLM para interpretar comunicados em texto livre | Aplicar regras fixas para todas as frases | Uma mesma instrução pode ser escrita de formas diferentes. O protótipo ainda precisa comparar a precisão em um conjunto maior de exemplos. |
| Indicar “Não informado” para responsável ou prazo ausente | Inferir a informação pelo contexto | Uma sugestão inventada pode virar uma atribuição ou prazo incorreto. |
| Testar a lógica com respostas simuladas | Depender de uma chamada ao modelo para cada teste | Os testes locais permitem reproduzir falhas sem depender de disponibilidade ou credenciais. |

## Testes e resultados

| Teste | Entrada ou situação | Esperado | Observado |
| --- | --- | --- | --- |
| Demonstração | Comunicado fictício e resposta simulada | Duas ações. Prazo de 30/11/2026 para a primeira e “Não informado” para a segunda. | Resultado exibido no notebook. |
| Prazo ausente | Segunda ação da amostra sem o campo prazo | Preencher com “Não informado”. | Teste aprovado no Colab. |
| Resposta inválida | Texto que não pode ser lido como JSON | Sinalizar resposta inválida. | Teste aprovado no Colab. |
| Entrada vazia | Arquivo de texto vazio | Encerrar com mensagem de erro antes de chamar o modelo. | Teste aprovado no Colab. |
| Requisição REST simulada | Resposta HTTP simulada no teste local | Montar a requisição e ler o conteúdo da resposta. | Teste aprovado localmente. |
| Integração no Devel | Tentativa de chamada ao modelo institucional com comunicado fictício | Obter resposta real e conferir a extração com a fonte. | O contêiner iniciou, mas a verificação do certificado TLS bloqueou a chamada. O erro se repetiu após reiniciar. |

## Limitações

O teste simulado verifica tratamento de entrada, estrutura da resposta e mensagens de erro. No Devel, o log identificou uma falha de validação TLS. Foi solicitado ao suporte o certificado ou caminho oficial da autoridade interna. A precisão da extração pelo modelo real continua sem evidência. A revisão humana permanece necessária para confirmar as ações, os responsáveis e os prazos contra o comunicado original.

## Uso de IA no desenvolvimento

O ChatGPT auxiliou na implementação do protótipo, na montagem do notebook, na preparação dos testes e neste relatório. O caso de uso e o exemplo vieram do trabalho já registrado. A verificação consistiu em rodar a demonstração e os testes locais e conferir o resultado exibido no Colab. A validação da chamada real permanece pendente.

## Reflexão

Um fluxo de gestão escolar precisa preservar informações ausentes de forma explícita para que a equipe possa revisá-las e decidir como agir. Uma resposta estruturalmente válida ainda precisa ser conferida quanto à fidelidade ao comunicado.

[Repositório inicial](https://github.com/zuleikcamorais/trendsia-p0-comunicados-escolares) · [Demonstração e resultados no Colab](https://colab.research.google.com/drive/1Cbekxk4_qE3dp5r-Qji8hzrfCavLlPca)
