# Avaliação de prontidão para uso real

Conclusão: ainda não aprovado para operação real como sistema principal.

## Execuções nesta revisão

- Suíte existente do Django: 48 testes aprovados, em banco isolado SQLite.
- Verificações adicionais de prontidão: 3 testes, 1 aprovado e 2 reprovados.
- Build Vite: aprovado, com aviso de compatibilidade futura da configuração.
- TypeScript (`tsc --noEmit`): aprovado.
- Migrações (`makemigrations --check --dry-run`): sem alterações pendentes de geração.
- Dependências Python (`pip check`): sem incompatibilidades declaradas.
- Django `check --deploy`: seis avisos, relativos a DEBUG, chave de desenvolvimento, HTTPS/HSTS e cookies seguros.

## Impedimentos identificados

1. **Autenticação de produtos em DEBUG:** GET de produtos sem autenticação retorna 200. A permissão `LocalDevelopmentOrAuthenticated`, em `produtos/views.py`, também é usada pelo CRUD. A configuração atual habilita DEBUG por padrão. Não expor essa configuração à rede de produção.
2. **Sessões após troca de senha:** um token emitido antes da alteração continua acessando usuários com HTTP 200. O teste de prontidão espera 401. Rever revogação de tokens e atualização do frontend após a troca.
3. **Configurações simuladas:** `frontend/src/pages/Settings.tsx` informa salvamento sem persistência, contém dados de empresa fictícios e simula envio de redefinição de senha. Os controles de segurança exibidos não implementam as proteções anunciadas.
4. **Exportação simulada:** o botão em `Reports.tsx` apenas exibe uma mensagem; não gera arquivo.
5. **Supabase não preparado:** settings fixa SQLite, e requirements não inclui driver PostgreSQL. Conexão, migração, SSL, concorrência e transações precisam ser validados no PostgreSQL escolhido.
6. **Operação de produção não homologada:** faltam evidências nesta revisão de implantação HTTPS, backup/restauração testados, monitoração e recuperação após falhas.

## Pontos de negócio para homologação

O saldo de caixa recebe vendas e parcelas por todos os meios de pagamento, inclusive PIX e cartões. Confirmar se o valor contado no fechamento representa dinheiro físico ou o total de todos os meios, pois isso muda a interpretação da diferença de caixa.

## Limites

Esta revisão executou testes de backend e verificações de frontend; não executou navegação visual ponta a ponta, teste no Supabase, auditoria de vulnerabilidades de dependências ou validação de impressora/integrações externas. Aprovação de testes existentes não garante ausência de falhas em cenários não cobertos.

Os dois testes de segurança reprovados permanecem em `api/test_production_readiness.py` como critérios de correção. A revisão não alterou regras de negócio nem configurações de implantação.
