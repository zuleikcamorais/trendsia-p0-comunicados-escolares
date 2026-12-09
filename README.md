# P0 TrendsIA — Comunicados escolares

## Objetivo

Ajudar a equipe gestora a extrair ações, responsáveis e prazos de comunicados escolares. O projeto oferece um programa em Python que recebe o comunicado no terminal e consulta um modelo de linguagem por API. Quando um dado estiver ausente no texto, a saída deve indicar **Não informado**.

## Primeiro caso de teste

Comunicado fictício: “A secretaria deve atualizar o inventário de tablets até 30/11/2026. A coordenação deve avisar os professores sobre a atualização.”

| Ação | Responsável | Prazo |
| --- | --- | --- |
| Atualizar o inventário de tablets | Secretaria | 30/11/2026 |
| Avisar os professores sobre a atualização | Coordenação | Não informado |

## Como executar

Clone o repositório público e entre na pasta do projeto. Use Python 3.10 ou posterior. O programa usa apenas a biblioteca padrão (argparse, json, pathlib e urllib), sem dependências externas.

```sh
python p0.py --demo
```

A demonstração lê um comunicado fictício e uma resposta simulada. Ela permite conferir a saída e o tratamento do prazo ausente sem conexão ou chave.

Veja `.env.example` para conhecer as variáveis e mantenha seus valores fora do Git. O programa lê as variáveis de ambiente do processo.

Para usar um modelo real, configure `P0_LLM_URL` com o endpoint completo de chat, `P0_LLM_MODEL` com o identificador do modelo e `P0_LLM_API_KEY` somente se o provedor exigir autenticação Bearer. O cliente espera um endpoint REST que aceite `model` e `messages` e responda com `choices[0].message.content`. Defina `P0_LLM_EXIGE_CHAVE=1` quando o provedor exigir credencial. Se a API aceitar o parâmetro `max_tokens`, configure `P0_LLM_MAX_TOKENS` com um inteiro positivo.

```sh
python p0.py --arquivo exemplos/comunicado.txt
```

Use comunicados fictícios para os testes. Mantenha credenciais nas variáveis de ambiente.

## Testes e evidências

```sh
python -m unittest discover -s tests -v
```

Os testes locais usam integração simulada e cobrem prazo ausente, resposta inválida, entrada vazia, requisição REST, credencial ausente e credencial inválida. O teste real usou o modelo interno do Devel e um comunicado fictício. Os logs do contêiner 379 registram o resultado e a condição de TLS do diagnóstico. A execução padrão deste repositório mantém a verificação TLS ativa. Se o provedor disponibilizar uma CA autorizada, siga a documentação dele para configurar a cadeia de confiança do Python.

[Relatório de execução](RELATORIO_EXECUCAO.md) · [Evidência real no Devel (acesso ao portal)](https://devel-llm.eastus.cloudapp.azure.com/container/379/logs/) · [Demonstração e testes no Colab](https://colab.research.google.com/drive/1Cbekxk4_qE3dp5r-Qji8hzrfCavLlPca)

## Decisões e limites

- O programa faz uma chamada por comunicado e valida a estrutura JSON antes de exibir o resultado.
- A instrução pede ao modelo que preserve as datas do texto e sinalize dados ausentes. A validação local confere a estrutura e não garante que uma informação extraída esteja correta.
- A revisão humana deve conferir as ações, os responsáveis e os prazos contra o comunicado.
- Esta versão foi preparada com assistência de IA na implementação e na documentação. O link do vídeo será incluído após a publicação.
