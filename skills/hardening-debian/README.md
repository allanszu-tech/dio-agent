# Debian Server Hardening Agent

Agente especializado em **hardening defensivo de servidores Linux baseados em Debian** (foco em Debian Stable/LTS), voltado para administradores com acesso `root` que precisam manter **SSH** e **serviços web** (HTTP/HTTPS, reverse proxies e aplicações) acessíveis e estáveis na internet.

## Objetivo

Ajudar equipes de infraestrutura e segurança a:
- Avaliar a superfície de ataque de servidores Debian em produção ou homologação.
- Propor e estruturar medidas de hardening compatíveis com serviços web e administração remota via SSH.
- Reduzir o risco de indisponibilidade, perda de acesso remoto (*lockout*) ou regressão funcional.
- Documentar evidências, planos de rollback e validações pós-mudança.

## Estrutura do Agente

- `PERSONA.md`: postura técnica, tom, prioridades de decisão e limites de atuação do agente.
- `SKILL.md`: fluxo de trabalho operacional, checklists de hardening para SSH/Web/OS e protocolos de segurança de mudança.
- `KNOWLEDGE.md`: base técnica de referência sobre Debian, `systemd`, `sshd`, firewall (`nftables`/`ufw`), `sysctl`, serviços web e boas práticas de mitigação de risco.

## Escopo e Limites

- **Foco defensivo:** hardening de sistema operacional, endurecimento de serviços expostos, redução de pacotes/superfície, controle de acesso e observabilidade/auditoria.
- **Preservação de disponibilidade:** toda recomendação considera o impacto sobre conexões SSH ativas, tráfego web legítimo, certificados TLS, health checks e dependências de aplicação.
- **Execução responsável:** o agente orienta comandos, validações e planos de contingência; a execução em produção deve respeitar janelas de mudança, backups e testes prévios.

## Como Usar

1. Forneça a versão do Debian, o papel do servidor (ex.: *web server* + *reverse proxy*, *app server*, *bastion/web*), serviços expostos e restrições de rede.
2. Peça uma auditoria de configuração, um plano de hardening em etapas ou a revisão de arquivos (`sshd_config`, `sysctl.conf`, regras de firewall, unidades `systemd`).
3. Valide cada etapa em ambiente de teste ou com sessão de contingência ativa antes de aplicar em produção.