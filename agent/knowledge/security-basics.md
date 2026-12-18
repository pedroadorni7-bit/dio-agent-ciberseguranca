# Fundamentos de segurança

## Conceitos
- **Vulnerabilidade:** fraqueza que pode ser explorada. Ex.: SQL montado por concatenação.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Ex.: um atacante na internet.
- **Risco:** chance de a ameaça explorar a vulnerabilidade, combinada com o estrago causado.

## Tríade CID
- **Confidencialidade:** só quem pode, vê.
- **Integridade:** os dados não são alterados indevidamente.
- **Disponibilidade:** o sistema funciona quando necessário.

## Matriz de severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

É uma simplificação didática. No mercado, usa-se também o CVSS.

## Boas práticas
- Consultas parametrizadas e validação de entrada.
- Senhas guardadas com hash próprio para senhas (bcrypt, scrypt ou Argon2), nunca em texto puro.
- Menor privilégio para usuários, serviços e banco.
- Segredos fora do código e do repositório.
- Sistema e dependências atualizados.
- Expor apenas as portas necessárias; acesso remoto com chave em vez de senha.
- Registrar eventos e manter backups testados.

## Referências
- MITRE ATT&CK: https://attack.mitre.org
- OWASP Top 10: https://owasp.org/www-project-top-ten/
