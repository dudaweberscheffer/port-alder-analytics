# Diagrama entidade-relacionamento: Port Alder Analytics

Versão em Mermaid (aparece desenhada no GitHub e na prévia do VS Code com a extensão Mermaid):

```mermaid
erDiagram
    hotels ||--o{ room_types : "tem"
    hotels ||--o{ daily_market : "registra por dia"
    hotels ||--o{ weekly_performance : "registra por semana"
    hotels ||--o{ rate_decisions : "toma"
    hotels ||--o{ reviews : "recebe"
    review_scenarios ||--o{ reviews : "classifica"

    hotels {
        text hotel_id PK
        text name
        text tier
    }
    room_types {
        text room_type_id PK
        text hotel_id FK
    }
    daily_market {
        text hotel_id PK, FK
        text date PK
        text hotel_name
        text tier
        int rooms_available
        int rooms_sold
        real room_revenue
        real comp_set_revpar
        real ari
        real mpi
    }
    weekly_performance {
        text hotel_id PK, FK
        text week_start PK
    }
    rate_decisions {
        text decision_id PK
        text hotel_id FK
        text week_start
        text action
        text outcome
        real rate_gap_pct
        real realised_uplift_pct
    }
    reviews {
        text review_id PK
        text hotel_id FK
        text scenario_id FK
        text stay_date
        int rating
        text sentiment
        int would_return
    }
    review_scenarios {
        text scenario_id PK
        text label
    }
```

## Relacionamentos

| Tabela pai | Tabela filha | Chave de ligação | Significado |
|---|---|---|---|
| hotels | room_types | hotel_id | um hotel tem vários tipos de quarto |
| hotels | daily_market | hotel_id | um hotel tem um registro por dia |
| hotels | weekly_performance | hotel_id | um hotel tem um registro por semana |
| hotels | rate_decisions | hotel_id | um hotel toma várias decisões de preço |
| hotels | reviews | hotel_id | um hotel recebe várias avaliações |
| review_scenarios | reviews | scenario_id | um cenário classifica várias avaliações |

> O diagrama mostra as colunas principais. A lista completa de colunas está no README do dataset.
> Confira com `PRAGMA table_info(nome_da_tabela);` no SQLite se os nomes batem com os seus arquivos.
## Fluxo de dados do projeto

```mermaid
flowchart LR
    A[Arquivos JSONL] --> B[banco.py]
    B --> C[(port_alder.db)]
    C --> D[dashboard.py - Streamlit]
    C --> E[Consulta.sql]
```

O painel consulta diretamente as tabelas SQLite com Pandas; não lê JSONL.
