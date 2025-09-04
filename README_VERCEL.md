# 🚀 Guia de Deployment no Vercel - Sistema CEAD

## 📋 Pré-requisitos

1. **Conta no GitHub**: Crie uma conta em https://github.com se não tiver
2. **Conta no Vercel**: Crie uma conta em https://vercel.com (pode usar a conta do GitHub)
3. **Git instalado**: Para fazer upload do código

## 🔧 Passo a Passo para Deployment

### 1. Preparar o Repositório no GitHub

1. **Criar novo repositório no GitHub**:
   - Acesse https://github.com/new
   - Nome: `sistema-cead-relatorios`
   - Marque como "Public" ou "Private" (sua escolha)
   - Clique em "Create repository"

2. **Fazer upload dos arquivos**:
   ```bash
   # No seu computador, navegue até a pasta do projeto
   cd relatorio_cead_backend
   
   # Inicializar git (se ainda não foi feito)
   git init
   
   # Adicionar todos os arquivos
   git add .
   
   # Fazer commit
   git commit -m "Sistema CEAD - Primeira versão"
   
   # Conectar com o repositório do GitHub (substitua SEU_USUARIO pelo seu usuário)
   git remote add origin https://github.com/SEU_USUARIO/sistema-cead-relatorios.git
   
   # Enviar para o GitHub
   git push -u origin main
   ```

### 2. Fazer Deployment no Vercel

1. **Acessar o Vercel**:
   - Vá para https://vercel.com
   - Faça login com sua conta do GitHub

2. **Importar projeto**:
   - Clique em "New Project"
   - Selecione "Import Git Repository"
   - Escolha o repositório `sistema-cead-relatorios`
   - Clique em "Import"

3. **Configurar o projeto**:
   - **Framework Preset**: Selecione "Other"
   - **Root Directory**: Deixe como está (.)
   - **Build Command**: Deixe vazio
   - **Output Directory**: Deixe vazio
   - **Install Command**: Deixe vazio

4. **Deploy**:
   - Clique em "Deploy"
   - Aguarde alguns minutos para o deployment ser concluído

### 3. Acessar o Sistema

Após o deployment, você receberá uma URL como:
`https://sistema-cead-relatorios.vercel.app`

## 🔐 Credenciais de Acesso

- **Usuário**: admin
- **Senha**: admin123

## 📱 Funcionalidades Disponíveis

✅ **Formulário de Relatórios**: Preenchimento completo com validação
✅ **Assinaturas Digitais**: 3 campos de assinatura com canvas HTML5
✅ **Responsivo**: Funciona em desktop e mobile
✅ **Banco de Dados**: SQLite em memória (dados temporários)
✅ **Validação**: Campos obrigatórios e validação de dados

## ⚠️ Limitações da Versão Vercel

- **Banco de Dados Temporário**: Os dados são perdidos a cada reinicialização (aproximadamente a cada 24h)
- **Sem Persistência**: Para dados permanentes, seria necessário integrar com um banco externo

## 🔄 Atualizações

Para fazer atualizações no sistema:

1. Modifique os arquivos localmente
2. Faça commit e push para o GitHub:
   ```bash
   git add .
   git commit -m "Descrição da atualização"
   git push
   ```
3. O Vercel fará o redeploy automaticamente

## 📞 Suporte

Se houver problemas no deployment:

1. Verifique os logs no painel do Vercel
2. Certifique-se de que todos os arquivos foram enviados para o GitHub
3. Verifique se o arquivo `vercel.json` está na raiz do projeto

## 🎯 Próximos Passos Recomendados

Para uso em produção com dados permanentes:

1. **Banco de Dados Externo**: Integrar com PostgreSQL (Supabase, Railway, etc.)
2. **Autenticação Avançada**: Sistema de usuários mais robusto
3. **Backup**: Sistema de backup dos relatórios
4. **Analytics**: Relatórios e estatísticas avançadas

---

**Sistema desenvolvido para Igreja Evangélica Assembleia de Deus em Pernambuco**
**Versão: 1.0 - Deployment Vercel**

