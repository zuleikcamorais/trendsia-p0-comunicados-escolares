# Relatório de execução — P0: Comunicados escolares

Zuleica Morais Firmino · TrendsIA · 08/12/2026

**Resultado.** O modelo institucional respondeu no Devel a um comunicado fictício e a saída coincidiu com as duas ações esperadas. A execução de diagnóstico usou uma exceção pontual de verificação do certificado.

## Problema e público

Equipes gestoras precisam identificar tarefas em comunicados escritos em texto livre. O protótipo organiza cada tarefa em três campos, ação, responsável e prazo. O exemplo usa um comunicado fictício sobre inventário de tablets e orientação aos professores.

## Evolução

- **Básico.** O problema foi delimitado e registrado no GitHub com uma entrada fictícia e a saída esperada. O primeiro fluxo em Python lê texto UTF-8 e formata a resposta em JSON.
- **Intermediário.** O cliente REST configura o acesso e trata falhas de entrada, credencial, comunicação e resposta.
- **Avançado.** A versão inclui testes locais independentes do modelo, configuração do limite de tokens e registros simples de execução. A demonstração e a suíte local foram conferidas em uma cópia limpa.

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
| Autenticação simulada | Chave obrigatória ausente e rejeição HTTP 401 simulada | Explicar a falha sem expor credenciais. | Dois testes locais aprovados. |
| Integração no Devel | Uma chamada real ao modelo institucional com comunicado fictício | Duas ações, responsáveis corretos e preservação do prazo ausente. | Aprovado no contêiner 379 em 08/12/2026 às 22h17 (Brasília). |

| Ação retornada pelo modelo | Responsável | Prazo |
| --- | --- | --- |
| Atualizar o inventário de tablets | secretaria | 30/11/2026 |
| Avisar os professores sobre a atualização | coordenação | Não informado |

## Limitações

A tentativa inicial no Devel falhou porque o contêiner não conseguia validar o certificado do servidor. Conforme a orientação do suporte e do fórum, o diagnóstico fez uma única chamada HTTPS sem verificar o certificado, com dados fictícios e sem credenciais. A conexão ficou criptografada sem confirmação da identidade do servidor. O cliente publicado segue com verificação ativa por padrão. A validação com o certificado oficial segue pendente no chamado IT-13.

A integração foi observada em um comunicado. É necessário testar mais entradas para avaliar a qualidade da extração. A equipe gestora deve conferir ações, responsáveis e prazos com o comunicado original.

[Logs do diagnóstico no Devel](https://devel-llm.eastus.cloudapp.azure.com/container/379/logs/) · [Orientação e devolutiva no fórum](https://ead.hardware.org.br/mod/forum/discuss.php?d=1265#p2809)

## Uso de IA no desenvolvimento

O ChatGPT auxiliou na implementação do protótipo, na montagem do notebook, na preparação dos testes e neste relatório. O caso de uso e o exemplo vieram do trabalho já registrado. A verificação consistiu em rodar a demonstração e os testes locais e conferir o resultado exibido no Colab. O teste real no Devel foi conferido nos logs e comparado com a entrada fictícia. As orientações do fórum e do suporte embasaram a exceção aplicada ao diagnóstico.

## Reflexão

Um fluxo de gestão escolar precisa preservar informações ausentes de forma explícita para que a equipe possa revisá-las e decidir como agir. Uma resposta estruturalmente válida ainda precisa ser conferida quanto à fidelidade ao comunicado.

[Repositório inicial](https://github.com/zuleikcamorais/trendsia-p0-comunicados-escolares) · [Demonstração e resultados no Colab](https://colab.research.google.com/drive/1Cbekxk4_qE3dp5r-Qji8hzrfCavLlPca)
