# P0 TrendsIA — Comunicados escolares

## Objetivo

Ajudar a equipe gestora a extrair ações, responsáveis e prazos de comunicados escolares. O projeto prevê um programa em Python que recebe o comunicado no terminal e consulta um modelo de linguagem por API. Quando um dado estiver ausente no texto, a saída deve indicar **Não informado**.

## Primeiro caso de teste

Comunicado fictício: “A secretaria deve atualizar o inventário de tablets até 30/11/2026. A coordenação deve avisar os professores sobre a atualização.”

| Ação | Responsável | Prazo |
| --- | --- | --- |
| Atualizar o inventário de tablets | Secretaria | 30/11/2026 |
| Avisar os professores sobre a atualização | Coordenação | Não informado |

## Como executar

Use Python 3.10 ou posterior. O programa usa apenas a biblioteca padrão.

```sh
python p0.py --demo
```

A demonstração lê um comunicado fictício e uma resposta simulada. Ela permite conferir a saída e o tratamento do prazo ausente sem conexão ou chave.

Veja `.env.example` para conhecer as variáveis e mantenha seus valores fora do Git. O programa lê as variáveis de ambiente do processo.

Para usar um modelo real, configure `P0_LLM_URL` com o endpoint completo de chat, `P0_LLM_MODEL` com o identificador do modelo e `P0_LLM_API_KEY` somente se o provedor exigir autenticação Bearer. O cliente espera um endpoint REST que aceite `model` e `messages` e responda com `choices[0].message.content`. A compatibilidade com o Devel institucional ainda precisa ser validada no guia e no ambiente do curso.

```sh
python p0.py --arquivo exemplos/comunicado.txt
```

Use comunicados fictícios para os testes. Mantenha credenciais nas variáveis de ambiente.

## Testes e evidências

```sh
python -m unittest discover -s tests -v
```

Os testes verificam prazo ausente, resposta inválida, entrada vazia e preparação de uma requisição REST com resposta simulada. A chamada ao modelo real permanece pendente.

[Relatório de execução](RELATORIO_EXECUCAO.md) · [Demonstração e testes no Colab](https://colab.research.google.com/drive/1Cbekxk4_qE3dp5r-Qji8hzrfCavLlPca)

## Decisões e limites

- O programa faz uma chamada por comunicado e valida a estrutura JSON antes de exibir o resultado.
- A instrução pede ao modelo que preserve as datas do texto e sinalize dados ausentes. A validação local confere a estrutura e não garante que uma informação extraída esteja correta.
- A revisão humana deve conferir as ações, os responsáveis e os prazos contra o comunicado.
- Esta versão foi preparada com assistência de IA na implementação e na documentação. A revisão e a demonstração da aluna ainda estão pendentes.
