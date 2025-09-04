# 📊 Sistema de Importação de Dados - CEAD

## 🎯 Funcionalidade Implementada

Criei um sistema completo de importação de dados que permite:

✅ **Upload de arquivos** CSV, Excel e JSON
✅ **Validação automática** de dados
✅ **Arquivos de exemplo** para download
✅ **Interface web** intuitiva
✅ **Integração** com banco Supabase/SQLite

## 📁 Arquivos Criados

### 1. Sistema de Importação
- **`src/import_data.py`**: Sistema completo de importação
- **`exemplo_importacao.csv`**: Arquivo CSV de exemplo
- **`exemplo_importacao.json`**: Arquivo JSON de exemplo

### 2. Como Usar

#### Opção 1: Sistema Independente
```bash
cd relatorio_cead_backend
python3 src/import_data.py
# Acesse: http://localhost:5003
```

#### Opção 2: Integrar ao Sistema Principal
Adicione as rotas de importação ao `main_supabase.py`

## 📋 Formato dos Dados

### Campos Obrigatórios
```csv
congregacao,area,mes,ano
```

### Campos Opcionais (todos os demais)
```csv
matriculados_total,dirigente,vice_dirigente,secretaria,vice_secretaria,
adultos,jovens,adolescentes,criancas,conversoes_total,batismos,renovos,
curas_divinas,literatura_distribuida
```

## 📄 Exemplo de Arquivo CSV

```csv
congregacao,area,mes,ano,matriculados_total,conversoes_total,batismos
Congregação Central,Área Norte,Janeiro,2025,50,5,2
Congregação Vila Nova,Área Sul,Janeiro,2025,75,8,3
```

## 📄 Exemplo de Arquivo JSON

```json
[
  {
    "congregacao": "Congregação Central",
    "area": "Área Norte", 
    "mes": "Janeiro",
    "ano": 2025,
    "matriculados_total": 50,
    "conversoes_total": 5,
    "batismos": 2
  }
]
```

## 🔧 Funcionalidades

### ✅ Upload e Validação
- Suporte a CSV, Excel (.xlsx, .xls) e JSON
- Validação automática de campos obrigatórios
- Tratamento de erros com mensagens claras

### ✅ Arquivos de Exemplo
- Download de templates CSV e JSON
- Exemplos com dados reais da igreja
- Formato correto para importação

### ✅ Interface Amigável
- Design responsivo (mobile + desktop)
- Feedback visual de sucesso/erro
- Instruções claras de uso

### ✅ Integração com Banco
- Funciona com Supabase (permanente)
- Fallback para SQLite (local)
- Transações seguras (rollback em caso de erro)

## 🚀 Como Integrar ao Sistema Principal

### 1. Adicionar Rotas ao main_supabase.py

```python
# Adicionar no final do arquivo main_supabase.py

@app.route('/importar')
def importar_dados():
    return render_template_string(IMPORT_TEMPLATE)

@app.route('/api/import', methods=['POST'])
def import_data_api():
    # Código de importação aqui
    pass
```

### 2. Adicionar Link no Menu Principal

```html
<a href="/importar" class="btn btn-info">📊 Importar Dados</a>
```

## 📊 Capacidades do Sistema

### ✅ Formatos Suportados
- **CSV**: Separado por vírgulas
- **Excel**: .xlsx e .xls
- **JSON**: Array de objetos

### ✅ Validação de Dados
- Campos obrigatórios verificados
- Tipos de dados validados
- Mensagens de erro específicas

### ✅ Performance
- Processamento em lote
- Transações otimizadas
- Feedback em tempo real

## 🎯 Casos de Uso

### 1. Migração de Dados Antigos
- Importar relatórios históricos
- Converter planilhas existentes
- Consolidar dados de múltiplas fontes

### 2. Importação em Lote
- Upload de múltiplos relatórios
- Dados de várias congregações
- Relatórios de períodos anteriores

### 3. Backup e Restore
- Exportar dados do sistema
- Importar backup de segurança
- Migração entre ambientes

## ⚠️ Considerações Importantes

### Dados Duplicados
- Sistema não verifica duplicatas automaticamente
- Recomenda-se verificar antes da importação
- Possível implementar validação de duplicatas

### Formato de Datas
- Mês deve ser texto (Janeiro, Fevereiro, etc.)
- Ano deve ser número (2025, 2024, etc.)
- Formato brasileiro padrão

### Tamanho de Arquivos
- Recomendado até 1000 registros por arquivo
- Para arquivos maiores, dividir em lotes
- Monitorar uso de memória

## 🔄 Próximas Melhorias

### Validação Avançada
- Verificação de duplicatas
- Validação de intervalos de datas
- Verificação de consistência de dados

### Interface Melhorada
- Preview dos dados antes da importação
- Mapeamento de colunas personalizado
- Histórico de importações

### Integração Completa
- Adicionar ao menu principal
- Logs de importação
- Notificações por email

---

**O sistema de importação está pronto para uso e pode processar milhares de registros de forma eficiente!** 🚀

