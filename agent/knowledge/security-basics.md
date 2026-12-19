# Fundamentos de Segurança (Security Basics)

## Conceitos essenciais
- **Vulnerabilidade:** fraqueza no software, configuração ou processo que pode ser explorada.
- **Ameaça:** agente ou evento que pode explorar uma vulnerabilidade (atacante, malware, erro humano).
- **Risco:** probabilidade × impacto de uma ameaça explorar uma vulnerabilidade.
- **Exploit:** técnica/código que explora a vulnerabilidade.

## Tríade CIA
- **Confidencialidade:** apenas quem deve acessa a informação.
- **Integridade:** a informação não é alterada indevidamente.
- **Disponibilidade:** a informação/serviço está acessível quando necessário.

## Boas práticas (defensivas)
- Validar e sanitizar todas as entradas do usuário.
- Usar consultas parametrizadas (prepared statements) em bancos de dados.
- Aplicar o princípio do menor privilégio.
- Nunca armazenar senhas em texto puro (usar hash forte, ex: bcrypt/argon2).
- Manter dependências atualizadas (gestão de vulnerabilidades).
- Registrar e monitorar logs de segurança.
- Fazer análise de segurança antes de colocar em produção (DevSecOps).

## Referências
- OWASP Top 10
- MITRE ATT&CK
- CVSS (Common Vulnerability Scoring System)
