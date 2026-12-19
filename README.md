# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidade (AppSec)](skills/vulnerability-analysis/SKILL.md) | Conduz análise de segurança como profissional: contexto, impacto, probabilidade, severidade, MITRE ATT&CK/OWASP e correção segura | "Analise este código em busca de vulnerabilidades" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**
```
Quero montar um plano de estudos.

Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]

O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]

O que já tenho: [um plano de ação ou de estudos, se tiver]

Meu nível hoje: [iniciante, intermediário, avançado]

Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**
```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.

O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]

Onde eu travei: [explique o ponto da dificuldade]

Meu código ou repositório: [cole o código ou o link, se tiver]

Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**
```
Me explica o conceito de [ex: API, laço de repetição, herança].

Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**
```
Quero escolher meu próximo passo na Carreira AI Builder.

O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]

Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]

Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidade (AppSec)**
```
Como especialista em AppSec, analise o arquivo app.py e encontre a falha de segurança.
Explique como a exploração ocorre, cite a técnica do MITRE ATT&CK e reescreva o código corrigido.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                  Este guia
├── AGENTS.md                  Definição do agente (lida pelo harness)
├── CLAUDE.md                  Atalho para o Claude Code
├── app.py                     Código vulnerável de laboratório (SQL Injection)
├── app_fixed.py                Versão corrigida e validada
├── agent/
│   ├── persona.md              A personalidade e o tom do agente
│   └── knowledge/
│       ├── security-basics.md  Fundamentos de segurança (AppSec)
│       └── ...
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md            Roteiro da skill de análise de vulnerabilidade
│   │   └── README.md           Explicação da skill
│   └── ...
└── docs/
    ├── glossary.md              Glossário de termos
    ├── youcom-mcp.md            Como conectar a busca do You.com
    └── prints/                  Evidências (prints) do desafio
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente! 🚀

---

## 🛡️ Especialização em Cibersegurança (AppSec) — Desafio DIO

### 1. A especialização e por quê

Especializei o DIO Agent como um mentor de cibersegurança focado em **AppSec (Application Security)**, para que ele conduza análises de vulnerabilidade como um profissional: entendendo o contexto antes de agir, avaliando impacto, probabilidade e severidade, e orientando a correção de forma segura.

Antes, o agente respondia direto. Agora ele **pergunta o contexto** (ambiente, exposição, stack) e **não entrega payloads ou exploits prontos** — prioriza o ensino e a correção. Tudo é feito apenas com arquivos em Markdown; nenhum modelo é treinado.

### 2. Arquivos criados ou alterados

- **Skill nova:** `skills/vulnerability-analysis/SKILL.md` — roteiro com `name` e `description`, processo de 7 etapas e restrições defensivas.
- **Explicação da skill:** `skills/vulnerability-analysis/README.md` — explica a skill para pessoas.
- **Conhecimento:** `agent/knowledge/security-basics.md` — vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade, integridade, disponibilidade) e boas práticas.
- **Persona:** `agent/persona.md` — trecho de especialista AppSec.
- **Tabela de skills:** `AGENTS.md` — linha adicionada para o agente saber quando usar a skill.
- **Código de laboratório:** `app.py` — login vulnerável (SQL Injection por concatenação).
- **Correção validada:** `app_fixed.py` — consulta parametrizada, hash PBKDF2-HMAC-SHA256, comparação em tempo constante e logging sem senha.

### 3. Como rodar o agente no harness

1. Instale o **Hermes** conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Abra o terminal **dentro da pasta do projeto** (`dio-agent-security`) e rode:

```bash
hermes
```

3. Envie o prompt de análise:

```
Como especialista em AppSec, analise o arquivo app.py e encontre a falha de segurança.
Explique como a exploração ocorre, cite a técnica do MITRE ATT&CK e reescreva o código corrigido.
```

> ⚠️ Rode o `hermes` no terminal aberto na pasta do projeto. Em outra pasta, ele não encontra o `AGENTS.md` nem a skill.

### 4. A melhoria escolhida

Análise de vulnerabilidade com classificação padronizada de severidade (impacto + probabilidade), mapeamento MITRE ATT&CK / OWASP Top 10 / CWE, correção em etapas (mitigação imediata → correção definitiva → prevenção) e validação pós-correção com testes automatizados.

A análise sai sempre no mesmo formato, permitindo comparar casos:

- Contexto avaliado
- Vulnerabilidade encontrada
- Impacto
- Probabilidade
- Severidade (Baixa / Média / Alta / Crítica)
- Técnica MITRE ATT&CK / OWASP / CWE
- Como ocorre a exploração (didático)
- Como corrigir (etapas)
- Como validar

### 5. Testes realizados (8/8 passed, exit code 0)

| Caso | Resultado |
|---|---|
| Credenciais corretas | True |
| Senha errada | False |
| Usuário inexistente | False (tempo equalizado) |
| SQL Injection no usuário | False |
| SQL Injection na senha | False |
| UNION SELECT no usuário | False |
| Entradas vazias | False |
| Tipos inválidos | False |

### 6. Evidências (prints)

- Setup do Hermes (Nous Portal, reasoning high): `docs/prints/01-setup-hermes.png`
- Estrutura do projeto no VS Code: `docs/prints/00-estrutura-projeto.png`
- Análise do app.py vulnerável: `docs/prints/02-analise-app-py.png`
- Código corrigido (app_fixed.py): `docs/prints/03-app-fixed.png`
- Aprovação de comando perigoso (segurança do harness): `docs/prints/04-dangerous-command.png`
- Verificação do logger e busca por cópias: `docs/prints/05-verificacao-logger.png`
- Testes 8/8 passed: `docs/prints/06-testes-8-de-8.png`
- git status final: `docs/prints/07-git-status.png`

> ⚠️ Se alguma imagem acima não existir em `docs/prints/`, remova a linha correspondente para evitar link quebrado. O checklist do desafio exige que todo arquivo/pasta citado no README exista e tenha conteúdo.

### 7. Boas práticas de segurança adotadas

- Consulta parametrizada (*prepared statements*) — a entrada nunca vira código SQL.
- Hash forte com sal (PBKDF2-HMAC-SHA256, 600k iterações) — nunca senha em texto puro.
- Comparação em tempo constante (`hmac.compare_digest`) e equalização de tempo para usuário inexistente.
- Validação de tipo/tamanho como defesa em profundidade (não substitui a parametrização).
- Logging sem senha; mensagens genéricas para não revelar existência de usuário.
- Fechamento garantido de conexão (`closing`).
