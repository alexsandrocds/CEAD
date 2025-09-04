# Sistema de Relatórios CEAD

Este é um sistema de relatórios para a Igreja Evangélica Assembleia de Deus em Pernambuco (CEAD). O sistema permite que os usuários criem, visualizem e gerenciem relatórios de atividades eclesiásticas.

## Funcionalidades

*   **Criação de Relatórios:** Os usuários podem criar relatórios detalhados com informações sobre frequência, atividades, conversões, etc.
*   **Visualização de Relatórios:** Os relatórios podem ser visualizados em um painel administrativo.
*   **Gerenciamento de Relatórios:** Os relatórios podem ser editados, excluídos e exportados para o Excel.
*   **Sistema de Login:** O sistema possui um sistema de login para proteger o acesso aos relatórios.
*   **Assinaturas Digitais:** Os relatórios podem ser assinados digitalmente.
*   **Workflow de Validação:** Os relatórios passam por um fluxo de validação antes de serem aprovados.

## Tecnologias Utilizadas

*   **Frontend:** HTML, CSS, JavaScript
*   **Backend:** Python, Flask
*   **Banco de Dados:** SQLite

## Como Executar o Projeto

1.  **Instale as dependências:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Inicialize o banco de dados:**

    ```bash
    python init_db.py
    ```

3.  **Execute o servidor:**

    ```bash
    python src/main.py
    ```

4.  **Acesse o sistema em seu navegador:**

    [http://localhost:5000](http://localhost:5000)

## Estrutura do Projeto

```
relatorio_cead_backend/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── relatorio.py
│   │   ├── usuario.py
│   │   └── workflow.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── relatorio.py
│   │   └── workflow.py
│   └── static/
│       ├── index.html
│       ├── painel.html
│       └── workflow.html
├── .gitignore
├── app.yaml
├── init_db.py
├── README.md
└── requirements.txt
```

## Contribuindo

Contribuições são bem-vindas! Por favor, abra uma issue para discutir o que você gostaria de mudar.

## Licença

Este projeto está licenciado sob a Licença MIT. Veja o arquivo `LICENSE` para mais detalhes.


