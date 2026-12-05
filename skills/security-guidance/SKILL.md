---
name: security-guidance
description: Auditoria de seguranca. Use antes de aceitar mudanca de backend.
---
Verifique: RLS habilitado e FORCADO em toda tabela com tenant_id; SET LOCAL app.tenant_id por transacao; hmac.compare_digest para segredo; webhook com assinatura e janela de replay; senha com argon2id; JWT com alg fixo e exp; CORS e TrustedHost em allowlist; SQL parametrizado; segredo fora do log; MAC e telefone validados por regex.