"""
Port Alder Analytics - Etapa 3: banco de dados SQLite

O que este script faz:
  1. Lê os 7 arquivos .jsonl do dataset.
  2. Cria o banco port_alder.db com chaves primárias e estrangeiras.
  3. Roda as consultas do arquivo consultas.sql e mostra os resultados
     (também salva tudo em resultados_consultas.txt).

Como rodar (nesta pasta):
    python banco.py                 # procura os .jsonl sozinho
    python banco.py caminho/dados   # ou diga onde eles estão

Só precisa de Python + Pandas (o SQLite já vem com o Python).
"""
import json
import sqlite3
import sys
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).resolve().parent
BANCO = AQUI / "port_alder.db"
SAIDA = AQUI / "resultados_consultas.txt"

# Ordem importa: as tabelas "pai" vêm antes das que apontam para elas.
TABELAS = ["hotels", "room_types", "review_scenarios", "daily_market",
           "weekly_performance", "rate_decisions", "reviews"]

# Chave primária de cada tabela. Em daily_market e weekly_performance há uma
# linha por hotel por dia (ou por semana), por isso a chave tem duas colunas.
PK = {"hotels": ["hotel_id"], "room_types": ["room_type_id"],
      "review_scenarios": ["scenario_id"], "rate_decisions": ["decision_id"],
      "reviews": ["review_id"], "daily_market": ["hotel_id", "date"],
      "weekly_performance": ["hotel_id", "week_start"]}

# Chaves estrangeiras: coluna -> (tabela, coluna) que ela referencia.
FK = {"hotel_id": ("hotels", "hotel_id"),
      "scenario_id": ("review_scenarios", "scenario_id"),
      "room_type_id": ("room_types", "room_type_id")}

COLUNAS_DATA = ["date", "week_start", "stay_date"]


def achar_pasta_dados():
    """Usa o caminho dado na linha de comando ou procura hotels.jsonl por perto."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    for c in [AQUI, AQUI / "dados", AQUI.parent / "dados", AQUI.parent, Path.cwd()]:
        if (c / "hotels.jsonl").exists():
            return c
    sys.exit("Não achei hotels.jsonl. Rode: python banco.py CAMINHO_DA_PASTA_DOS_DADOS")


def ler(pasta, nome):
    arq = pasta / f"{nome}.jsonl"
    if not arq.exists():
        raise FileNotFoundError(f"Arquivo necessário não encontrado: {arq}")
    df = pd.read_json(arq, lines=True, convert_dates=False)
    for col in COLUNAS_DATA:                       # datas viram texto AAAA-MM-DD
        if col in df.columns:
            df[col] = pd.to_datetime(df[col]).dt.strftime("%Y-%m-%d")
    for col in df.columns:                         # listas/dicionários viram texto JSON
        if df[col].map(lambda v: isinstance(v, (list, dict))).any():
            df[col] = df[col].map(lambda v: json.dumps(v) if isinstance(v, (list, dict)) else v)
    return df


def tipo_sql(serie):
    if pd.api.types.is_bool_dtype(serie) or pd.api.types.is_integer_dtype(serie):
        return "INTEGER"
    if pd.api.types.is_float_dtype(serie):
        return "REAL"
    return "TEXT"


def criar_tabela(con, nome, df, restricoes=True):
    """Cria a tabela com tipos, PK e FK e insere os dados."""
    partes = [f'"{c}" {tipo_sql(df[c])}' for c in df.columns]
    if restricoes:
        pk = PK.get(nome, [])
        if pk and all(c in df.columns for c in pk):
            partes.append("PRIMARY KEY (" + ", ".join(f'"{c}"' for c in pk) + ")")
        for col, (tab, ref) in FK.items():
            if col in df.columns and tab != nome:
                partes.append(f'FOREIGN KEY ("{col}") REFERENCES "{tab}"("{ref}")')
    con.execute(f'DROP TABLE IF EXISTS "{nome}"')
    con.execute(f'CREATE TABLE "{nome}" (' + ", ".join(partes) + ")")
    df.to_sql(nome, con, if_exists="append", index=False)


def importar(con, pasta):
    con.execute("PRAGMA foreign_keys = ON")
    for nome in TABELAS:
        df = ler(pasta, nome)
        pk = PK[nome]
        if df.empty or df[pk].isna().any().any() or df.duplicated(pk).any():
            raise ValueError(f"Tabela {nome}: registros vazios ou chave primária nula/duplicada.")
        criar_tabela(con, nome, df, restricoes=True)
        print(f"  {nome}: {len(df):,} linhas".replace(",", "."))
    # Índices nas colunas de ligação, para as consultas ficarem rápidas
    for tab in TABELAS:
        cols = [r[1] for r in con.execute(f'PRAGMA table_info("{tab}")')]
        for c in ("hotel_id", "hotel_name", "scenario_id", "year"):
            if c in cols:
                con.execute(f'CREATE INDEX IF NOT EXISTS idx_{tab}_{c} ON "{tab}"("{c}")')
    con.commit()


def rodar_consultas(con):
    arquivo = next((AQUI / n for n in ("Consulta.sql", "consultas.sql") if (AQUI / n).is_file()), None)
    if arquivo is None:
        raise FileNotFoundError("Coloque Consulta.sql ao lado de banco.py.")
    texto = arquivo.read_text(encoding="utf-8-sig")
    blocos = [b for b in texto.split("-- Consulta ")[1:]]
    saida = []
    for bloco in blocos:
        titulo, _, sql = bloco.partition("\n")
        sql = sql.strip().rstrip(";")
        try:
            df = pd.read_sql_query(sql, con)
            corpo = df.to_string(index=False)
        except Exception as erro:                  # mostra o erro e segue para a próxima
            corpo = f"ERRO: {erro}"
        cabecalho = f"=== Consulta {titulo.strip()} ==="
        print("\n" + cabecalho + "\n" + corpo)
        saida.append(cabecalho + "\n" + corpo + "\n")
    SAIDA.write_text("\n".join(saida), encoding="utf-8")
    print(f"\nResultados salvos em {SAIDA.name}")


if __name__ == "__main__":
    from contextlib import closing
    import tempfile

    pasta = achar_pasta_dados()
    print(f"Lendo os dados de: {pasta}")
    # Monta uma cópia temporária: se houver erro, preserva o banco anterior.
    try:
        with tempfile.TemporaryDirectory(dir=AQUI) as tmp:
            novo = Path(tmp) / BANCO.name
            with closing(sqlite3.connect(novo)) as con:
                importar(con, pasta)
                if con.execute("PRAGMA foreign_key_check").fetchone():
                    raise ValueError("Há relacionamentos inválidos no banco.")
                if con.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                    raise ValueError("Falha na integridade do SQLite.")
            novo.replace(BANCO)
        print(f"Banco criado: {BANCO}")
        with closing(sqlite3.connect(BANCO)) as con:
            rodar_consultas(con)
    except (OSError, sqlite3.Error, ValueError, KeyError) as erro:
        sys.exit(f"Erro: {erro}")
