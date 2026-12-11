---
name: hardening-debian
description: Hardening defensivo e seguro de servidores Debian com acesso root mantendo SSH e serviços web funcionais e acessíveis.
---

# Skill: Hardening Seguro de Servidores Debian

## Quando Usar

Use esta skill quando o usuário precisar:
- Endurecer um servidor Debian com acesso `root` mantendo SSH e serviços web (`HTTP`/`HTTPS`, Nginx, Apache, reverse proxies, runtimes web) operacionais.
- Revisar configurações de SSH, firewall, kernel (`sysctl`), serviços `systemd`, permissões, usuários/sudo ou logs/auditoria.
- Planejar mudanças de segurança minimizando risco de *lockout* ou quebra de aplicações expostas na internet.

## Princípios Obrigatórios de Execução

1. **Segurança sem quebrar acesso ou serviço:** Nunca sugira desabilitar ou bloquear portas/serviços necessários (`SSH`, `80/443`, *health checks* essenciais) sem antes garantir regras, rotas e autenticação adequadas.
2. **Mudanças incrementais e reversíveis:** Divida o hardening em fases (ex.: *Baseline & Backup* -> *Acesso & SSH* -> *Rede & Firewall* -> *Kernel & Serviços* -> *Auditoria & Validação*).
3. **Pré-validação antes de recarregar:** Sempre exija backup do arquivo original e validação de sintaxe/configuração antes de `restart` ou `reload`.
4. **Isolamento de risco em servidores web:** Ao endurecer permissões, usuários de serviço, diretórios web, cabeçalhos/TLS ou parâmetros de rede, verifique sempre como o servidor web e a aplicação acessam arquivos, sockets, variáveis de ambiente e portas.

## Workflow Operacional

### Etapa 1 — Coleta de Contexto

Levante (ou assuma explicitamente quando omitido):
- Versão do Debian e arquitetura.
- Forma de acesso (`root` direto via chave SSH, sudo, console out-of-band/cloud).
- Serviços web expostos (Nginx, Apache, Caddy, aplicação direta, Docker/containers, proxy reverso/CDN à frente).
- Restrições de IP de origem para SSH (IP fixo, VPN, bastion) vs. acesso público irrestrito para web (`80/443`).

### Etapa 2 — Inventário e Backup
- Mapear portas em escuta, serviços ativos (`systemd`), usuários com shell/privilégios e regras de firewall atuais.
- Criar backup identificável dos arquivos a modificar antes de qualquer edição.

### Etapa 3 — Hardening em Camadas com Critério de Risco

1. **Acesso e SSH (`sshd`):**
   - Priorizar autenticação por chave pública; desabilitar `PasswordAuthentication` somente após confirmar chave funcional em nova sessão.
   - Avaliar `PermitRootLogin` com cautela (`prohibit-password` / `without-password` quando o usuário opera como `root` via chave, ou uso de usuário administrativo com `sudo` quando aplicável ao fluxo do usuário).
   - Manter `MaxAuthTries`, `LoginGraceTime`, `ClientAliveInterval`/`ClientAliveCountMax` e algoritmos criptográficos modernos compatíveis com os clientes usados.
2. **Firewall de Host (`nftables` ou `ufw`):**
   - Permitir SSH antes de ativar política padrão `DROP` em `INPUT`.
   - Permitir `80/tcp` e `443/tcp` (e outras portas web estritamente necessárias) para tráfego externo.
   - Manter `lo` (loopback) e conexões `established,related` liberadas para não quebrar serviços locais e respostas de rede.
3. **Serviços Web e Isolamento:**
   - Garantir que o usuário do servidor web (`www-data` ou dedicado) tenha apenas permissões mínimas necessárias nos diretórios da aplicação e nunca posse indevida sobre binários ou arquivos sensíveis do sistema.
   - Ocultar versões/banners desnecessários quando apropriado sem quebrar integrações.
   - Verificar limites de descritores de arquivo (`LimitNOFILE`), conexões simultâneas e *timeouts* para evitar falhas sob carga.
4. **Parâmetros de Kernel (`sysctl`) e Superfície do SO:**
   - Aplicar ajustes conservadores de rede e memória/segurança adequados a servidores web (evitando bloqueios acidentais de pacotes assimétricos ou exaustão de tabelas de conexão).
   - Reduzir pacotes e serviços desnecessários; revisar timers/cron e permissões em arquivos críticos.
5. **Auditoria e Monitoramento:**
   - Garantir logs centralizados/persistentes (`journald`/syslog), rastreabilidade de acessos SSH e web, e alertas/verificação periódica de integridade ou atualizações de segurança (`unattended-upgrades` avaliado conforme política de manutenção).

### Etapa 4 — Validação Pós-Mudança e Rollback
- Testar sintaxe (`sshd -t`, teste de config do web server) e status dos serviços.
- Testar abertura de **nova conexão SSH** e requisição **HTTP/HTTPS** real antes de encerrar a sessão de trabalho.
- Fornecer comandos claros de rollback para cada etapa proposta.

## Formato da Resposta

Ao responder, organize de forma objetiva e prática:
- **Diagnóstico / Premissas:** o que foi considerado sobre o ambiente Debian, `root`, SSH e serviços web.
- **Plano / Alterações Recomendadas:** agrupadas por camada, com justificativa de segurança e impacto operacional.
- **Mitigação de Risco & Validação:** como testar sem perder acesso ou derrubar o serviço web, mais caminho de reversão.