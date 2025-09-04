# 🗄️ Configuração Supabase - Banco de Dados Permanente

## 🎯 Por que Supabase?

✅ **Gratuito**: 500 MB de PostgreSQL
✅ **Permanente**: Dados nunca resetam
✅ **Confiável**: Backup automático
✅ **Escalável**: Até 50.000 usuários/mês
✅ **Interface**: Painel de administração

## 🚀 Passo a Passo - Configuração

### 1. Criar Conta no Supabase

1. Acesse: https://supabase.com
2. Clique em "Start your project"
3. Faça login com GitHub (recomendado)

### 2. Criar Novo Projeto

1. Clique em "New Project"
2. **Nome**: `sistema-cead-relatorios`
3. **Senha do Banco**: Crie uma senha forte (anote!)
4. **Região**: South America (São Paulo)
5. Clique em "Create new project"
6. Aguarde 2-3 minutos para provisionar

### 3. Obter Credenciais

No painel do Supabase:
1. Vá em "Settings" → "Database"
2. Anote as informações:
   - **Host**: `db.xxx.supabase.co`
   - **Database**: `postgres`
   - **Username**: `postgres`
   - **Password**: (a senha que você criou)
   - **Port**: `5432`

### 4. Configurar Variáveis de Ambiente

Crie arquivo `.env` na raiz do projeto:

```env
# Supabase Database Configuration
DATABASE_URL=postgresql://postgres:SUA_SENHA@db.xxx.supabase.co:5432/postgres
SUPABASE_URL=https://xxx.supabase.co
SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### 5. Atualizar Código

O sistema será automaticamente atualizado para usar o Supabase!

## 🔧 Vantagens da Configuração

### ✅ Dados Permanentes
- Nunca resetam (diferente do Vercel)
- Backup automático diário
- Recuperação point-in-time

### ✅ Performance
- PostgreSQL otimizado
- Conexões pooling
- Cache automático

### ✅ Escalabilidade
- Até 500 MB gratuito
- Upgrade fácil se necessário
- Suporte a milhares de usuários

### ✅ Administração
- Interface web completa
- Editor SQL integrado
- Logs e métricas

## 📊 Limites do Plano Gratuito

- **Banco de Dados**: 500 MB
- **Usuários Ativos**: 50.000/mês
- **Requests API**: Ilimitadas
- **Bandwidth**: 5 GB/mês
- **Storage**: 1 GB

## 🔄 Migração dos Dados

Se você já tem dados no sistema local:
1. Exporte via painel administrativo
2. Importe no Supabase via interface
3. Ou use script de migração automática

## 🆘 Suporte

- **Documentação**: https://supabase.com/docs
- **Comunidade**: https://github.com/supabase/supabase/discussions
- **Status**: https://status.supabase.com

---

**Com Supabase, seus dados estarão seguros e permanentes!**

