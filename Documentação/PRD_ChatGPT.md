# PRD — Port Alder Analytics

**Product Requirements Document — Documento de Requisitos do Produto**

| Identificação | Informação |
|---|---|
| Projeto | Port Alder Analytics |
| Curso | Ciência de Dados — LabEduc |
| Autora | Eduarda Weber Scheffer |
| Versão | 3.1 |
| Última atualização | 01/12/2026 |
| Status | Em fase de finalização e validação |

---

# 1. Visão geral do projeto

## 1.1. Nome

Port Alder Analytics — Inteligência Hoteleira.

## 1.2. Descrição

O Port Alder Analytics é um projeto de Ciência de Dados desenvolvido para analisar o desempenho financeiro, operacional e competitivo de 14 hotéis localizados na cidade fictícia de Port Alder.

O projeto utiliza dados sintéticos referentes aos anos de 2027 e 2028, permitindo compreender o comportamento do mercado hoteleiro, avaliar estratégias de preços, analisar a satisfação dos hóspedes e identificar oportunidades de melhoria.

A solução reúne programação, exploração de dados, estatística, modelagem de banco de dados, consultas SQL, visualizações interativas e documentação.

## 1.3. Problema identificado

Os gestores hoteleiros precisam analisar uma grande quantidade de informações relacionadas a receitas, ocupação, preços, concorrentes e avaliações dos hóspedes.

Como essas informações estão distribuídas em diferentes arquivos, torna-se difícil identificar padrões, comparar resultados e tomar decisões.

## 1.4. Solução proposta

Desenvolver uma plataforma que centralize as informações dos hotéis e transforme dados complexos em indicadores, gráficos, tabelas e análises acessíveis.

## 1.5. Público-alvo

- Gestores de hotéis.
- Administradores hoteleiros.
- Analistas de dados.
- Profissionais responsáveis por estratégias de preços.
- Associação de Hoteleiros de Port Alder.

---

# 2. Objetivos

## 2.1. Objetivo geral

Desenvolver um sistema de análise de dados hoteleiros que facilite a interpretação dos resultados e auxilie na tomada de decisões financeiras e operacionais.

## 2.2. Objetivos específicos

- Explorar e compreender os arquivos do conjunto de dados.
- Organizar as informações em um banco de dados relacional.
- Desenvolver consultas utilizando SQL.
- Comparar o desempenho dos 14 hotéis.
- Analisar receitas, ocupação e preços.
- Identificar padrões sazonais.
- Avaliar as estratégias semanais de preços.
- Analisar a satisfação dos hóspedes.
- Identificar os principais elogios e reclamações.
- Investigar relações entre avaliações e desempenho financeiro.
- Analisar o impacto dos eventos da cidade.
- Elaborar uma projeção para 2029.
- Desenvolver visualizações interativas.
- Documentar o processo de desenvolvimento.
- Aplicar os conhecimentos adquiridos durante o curso de Ciência de Dados.

---

# 3. Perguntas norteadoras

## 3.1. Como os hotéis se saem em comparação com seus concorrentes?

Analisar:

- Taxa de ocupação.
- Receita de hospedagem.
- Receita total.
- Diária média — ADR.
- Receita por quarto disponível — RevPAR.
- Índice de geração de receita — RGI.
- Índice de diária média — ARI.
- Índice de penetração de mercado — MPI.
- Desempenho por categoria.
- Posicionamento dos hotéis em relação aos concorrentes.

## 3.2. As decisões semanais de preços estão funcionando?

Analisar:

- Decisões de aumentar, manter ou reduzir as tarifas.
- Tarifas praticadas pelos hotéis.
- Tarifa de referência do mercado — MARS.
- Variação realizada do RevPAR.
- Resultados esperados e realizados.
- Percentual de decisões com resultados melhores, piores ou dentro do esperado.

## 3.3. Qual é a relação entre as avaliações dos hóspedes e o desempenho financeiro?

Analisar:

- Notas médias.
- Quantidade de avaliações.
- Distribuição das notas.
- Comentários positivos e negativos.
- Sentimentos dos hóspedes.
- Critérios de satisfação.
- Intenção de retorno.
- Relação entre avaliações e RevPAR.
- Correlações entre indicadores financeiros e satisfação.

---

# 4. Base de dados

## 4.1. Fonte

**Nice Rooms: Hotel Revenue, MARS and Reviews**

Disponível em:

https://www.kaggle.com/datasets/crissymoon/nice-rooms-hotel-revenue-rate-intelligence

Licença: Creative Commons Attribution 4.0 International — CC BY 4.0.

## 4.2. Características

| Informação | Quantidade |
|---|---:|
| Hotéis | 14 |
| Tipos de quartos | 42 |
| Registros diários | 10.192 |
| Registros semanais | 1.456 |
| Decisões de preços | 1.442 |
| Avaliações | 12.077 |
| Cenários de avaliações | 11 |
| Semanas | 104 |
| Período | 04/01/2027 a 31/12/2028 |
| Moeda | Dólar americano — USD |

## 4.3. Natureza dos dados

Todos os hotéis, hóspedes, preços, reservas e avaliações são fictícios e foram gerados por simulação.

Os resultados representam exclusivamente o cenário de Port Alder e não devem ser generalizados para o mercado hoteleiro real.

Durante o desenvolvimento, também foram utilizados dados simulados de teste para verificar o funcionamento dos scripts. Esses dados de teste devem ser diferenciados dos arquivos originais do dataset.

## 4.4. Arquivos

| Arquivo | Finalidade |
|---|---|
| hotels.jsonl | Informações gerais dos hotéis |
| room_types.jsonl | Tipos e características dos quartos |
| daily_market.jsonl | Desempenho financeiro e operacional diário |
| weekly_performance.jsonl | Desempenho semanal |
| rate_decisions.jsonl | Decisões semanais de preços |
| reviews.jsonl | Avaliações individuais dos hóspedes |
| review_scenarios.jsonl | Motivos e cenários das avaliações |
| README.md | Documentação original do conjunto de dados |

## 4.5. Categorias dos hotéis

| Original | Tradução |
|---|---|
| Luxury | Luxo |
| Upscale | Superior |
| Boutique | Boutique |
| Midscale | Intermediário |
| Economy | Econômico |

---

# 5. Tecnologias e ferramentas

| Tecnologia | Finalidade |
|---|---|
| Python | Programação e processamento dos dados |
| Pandas | Organização, tratamento e análise |
| Plotly Express | Gráficos interativos |
| Plotly Graph Objects | Gráficos personalizados |
| Streamlit | Desenvolvimento do dashboard |
| HTML | Componentes personalizados da interface |
| CSS | Identidade visual |
| WordCloud | Nuvens de palavras |
| SQL | Consultas ao banco de dados |
| SQLite | Banco de dados relacional |
| JavaScript | Interatividade complementar, quando utilizada |
| Google Colab | Desenvolvimento dos notebooks |
| Jupyter Notebook | Documentação das análises |
| VS Code | Ambiente de desenvolvimento |
| GitHub | Armazenamento e publicação dos arquivos |
| ChatGPT e Claude | Apoio ao planejamento, programação e revisão |

HTML, CSS, JavaScript e Chart.js também foram considerados durante o planejamento de uma versão web independente. Não devem ser apresentados como tecnologias efetivamente utilizadas na versão final sem confirmação nos arquivos entregues.

## 5.1. Instalação das bibliotecas

```powershell
python -m pip install pandas streamlit plotly wordcloud
```

## 5.2. Execução do dashboard

```powershell
python -m streamlit run dashboard.py
```

Endereço local:

http://localhost:8501/

## 5.3. Formato de entrega

A versão demonstrada do dashboard utiliza Streamlit e necessita de um servidor Python.

É necessário confirmar se esse formato atende ao enunciado ou se será exigida uma versão HTML independente, executável diretamente no navegador.

---

# 6. Identidade visual

## 6.1. Conceito

A identidade visual busca transmitir elegância, modernidade e profissionalismo, utilizando referências de dashboards financeiros e hoteleiros.

Inicialmente, foram estudados layouts claros com vinho, bege e branco. Durante o desenvolvimento, foi adotado um tema escuro com degradês e cartões translúcidos.

## 6.2. Paleta de cores

| Cor | Código | Aplicação |
|---|---|---|
| Marrom escuro | #241214 | Fundo |
| Marrom vinho | #33191C | Cartões |
| Vinho | #86272B | Identidade principal |
| Vermelho suave | #B5484C | Degradês |
| Coral | #E4605C | Destaques |
| Rosa claro | #F2B8A8 | Elementos secundários |
| Bege | #F5F0E5 | Textos |
| Verde | #5FB08A | Resultados positivos |
| Dourado areia | #C9A66B | Resultados intermediários |
| Marrom de borda | #5A2D33 | Contornos |

## 6.3. Tipografia

- Poppins, quando disponível.
- Segoe UI ou fonte do sistema como alternativa.
- Títulos destacados.
- Números de indicadores em evidência.
- Textos explicativos simples e legíveis.

## 6.4. Componentes visuais

- Menu lateral.
- Cartões de indicadores.
- Bordas arredondadas.
- Degradês.
- Efeito de vidro.
- Gráficos interativos.
- Tabelas comparativas.
- Avaliações com estrelas.
- Comentários em formato de balões.
- Caixas de interpretação chamadas “Em resumo”.

## 6.5. Referências

Dashboard hoteleiro:

https://shadcnuikit.com/dashboard/hotel

Indicadores hoteleiros:

https://blog.hospedin.com/dashboard-hoteleiro/

Vídeo utilizado como referência para programação com Python:

https://youtu.be/P6E_Kts9pxE

Também foram utilizados protótipos visuais personalizados, desenvolvidos durante as conversas com inteligência artificial.

---

# 7. Estrutura do dashboard

O dashboard foi organizado em quatro seções principais:

1. Visão geral.
2. Desempenho dos hotéis.
3. Estratégias de preços.
4. Avaliações dos hóspedes.

A análise de eventos e a projeção para 2029 foram acrescentadas ao planejamento e relatadas como implementadas em versões posteriores, devendo ser verificadas no código final.

---

# 8. Filtros e interatividade

## 8.1. Filtros gerais

- Hotel.
- Categoria.
- Ano.
- Intervalo de datas.

Os filtros devem permitir selecionar um ou mais hotéis e categorias.

## 8.2. Comportamento esperado

Ao alterar os filtros, o dashboard deverá atualizar:

- Indicadores.
- Gráficos.
- Tabelas.
- Rankings.
- Resumos automáticos.
- Avaliações.
- Análises correspondentes.

Quando não houver dados disponíveis, o sistema deverá apresentar uma mensagem explicativa.

## 8.3. Filtros das avaliações

- Nota de 1 a 5.
- Sentimento.
- Cenário.
- Quantidade de comentários apresentados.

## 8.4. Validação dos filtros da projeção

As hipóteses da projeção devem acompanhar a seleção de hotéis e categorias.

Foi identificado que componentes do Streamlit com `key` podem preservar valores anteriores mesmo após alterações nos filtros.

Deverá ser testada a atualização das hipóteses e, se necessário, corrigido o gerenciamento do estado dos componentes.

---

# 9. Funcionalidades do dashboard

## 9.1. Visão geral

Objetivo: apresentar os principais resultados financeiros e operacionais dos hotéis.

### Indicadores

- Receita de hospedagem.
- Receita total, quando calculada com receitas adicionais.
- Taxa de ocupação.
- Diária média — ADR.
- Receita por quarto disponível — RevPAR.
- Índice de geração de receita — RGI.
- Nota média dos hóspedes.

### Visualizações

- Comparação do RevPAR entre hotéis.
- Evolução mensal da ocupação.
- Comparação entre 2027 e 2028.
- Mapa de calor da ocupação por hotel e mês.
- Tabela de indicadores anuais.
- Resumo automático dos resultados.

### Complementos

- Análise dos eventos da cidade.
- Projeção para 2029.
- Comparação de ocupação, ADR e RevPAR por categoria.

O gráfico comparativo por categoria foi identificado como uma melhoria ainda necessária na revisão técnica mais recente.

## 9.2. Desempenho dos hotéis

Objetivo: identificar a posição de cada hotel em relação aos concorrentes.

### Funcionalidades

- Comparação do RGI.
- Comparação da ocupação.
- Ranking de hotéis.
- Tabela com indicadores financeiros.
- Avaliações representadas por estrelas.
- Gráfico de dispersão com quadrantes.
- Resumo automático dos melhores e piores resultados.

### Gráfico de quadrantes

O eixo horizontal representa o ARI e o eixo vertical representa o MPI.

O valor 100 representa a igualdade em relação aos concorrentes.

| Quadrante | Interpretação |
|---|---|
| Superior direito | Preço e ocupação acima dos concorrentes |
| Superior esquerdo | Preço abaixo e ocupação acima dos concorrentes |
| Inferior direito | Preço acima e ocupação abaixo dos concorrentes |
| Inferior esquerdo | Preço e ocupação abaixo dos concorrentes |

### Ranking dos hotéis

A tabela deverá apresentar:

- Posição.
- Hotel.
- Categoria.
- Ocupação.
- ADR.
- RevPAR.
- RGI.
- Avaliação média.

### Melhorias complementares

- Comparação direta entre dois hotéis.
- Recomendações estratégicas.
- Exportação dos resultados em CSV.

Essas funcionalidades devem ser verificadas na versão final antes de serem marcadas como concluídas.

## 9.3. Estratégias de preços

Objetivo: analisar os resultados das decisões semanais de preços.

### Indicadores

- Quantidade de decisões.
- Variação média realizada do RevPAR.
- Distância média em relação ao MARS.
- Percentual de decisões com melhora no RevPAR.

### Tipos de estratégia

| Original | Tradução |
|---|---|
| Raise | Aumentar |
| Hold | Manter |
| Lower | Reduzir |

### Resultados

| Original | Tradução | Cor |
|---|---|---|
| Better | Melhor | Verde |
| In line | Dentro do esperado | Bege |
| Worse | Pior | Vermelho |

### Visualizações

- Evolução semanal dos preços praticados e do MARS.
- Histograma dos desvios em relação ao MARS.
- Distribuição dos resultados por estratégia.
- Gráfico de dispersão entre ADR e ocupação.
- Tamanho das bolhas representando RevPAR.
- Tabela da variação média do RevPAR por estratégia.
- Resumos explicativos.

Uma melhora observada após uma decisão não comprova que essa decisão tenha sido a causa do resultado.

## 9.4. Avaliações dos hóspedes

Objetivo: compreender a satisfação dos hóspedes e investigar sua relação com o desempenho financeiro.

### Indicadores

- Nota média.
- Quantidade de avaliações.
- Percentual de notas 5.
- Percentual de notas 1 e 2.
- Percentual de hóspedes que voltariam.
- Percentual de avaliações respondidas pelo hotel.

### Comentários

Cada cartão apresenta:

- Nome do hotel.
- Estrelas.
- Título da avaliação.
- Comentário.
- Data da estadia.
- Canal.
- Cenário relacionado.

Os hóspedes são fictícios e anônimos.

### Critérios

- Limpeza.
- Conforto.
- Atendimento.
- Localização.
- Custo-benefício.
- Qualidade do sono.

### Visualizações

- Ranking de avaliações.
- Estrelas por hotel.
- Distribuição das notas.
- Gráfico de sentimentos por cenário.
- Mapa de calor dos critérios.
- Evolução mensal das avaliações.
- Gráfico Sankey.
- Nuvens de palavras positivas e negativas.
- Frequência de palavras.
- Gráfico de dispersão entre nota e RevPAR.
- Nota média por segmento.
- Correlação entre satisfação e desempenho financeiro.

## 9.5. Cenários das avaliações

| Cenário original | Tradução proposta |
|---|---|
| Stay exceeded expectations | Estadia acima das expectativas |
| Location and access | Localização e acesso |
| Breakfast and food | Café da manhã e alimentação |
| Service recovery | Resolução de problemas no atendimento |
| Room condition | Condições dos quartos |
| Noise and sleep | Barulho e qualidade do sono |
| Check-in and queue | Check-in e filas |
| Billing and charges | Cobranças e pagamentos |
| Wifi and connectivity | Wi-Fi e conectividade |
| Cleanliness | Limpeza |
| Group or family stay | Estadia em grupo ou família |

### Validação das traduções

A tradução dos cenários deve utilizar, preferencialmente, um dicionário com os 11 nomes originais.

Traduzir por trechos de palavras pode causar traduções repetidas e fazer com que cenários diferentes sejam agrupados incorretamente nos gráficos e no Sankey.

Os nomes exatos deverão ser conferidos no arquivo `review_scenarios.jsonl`.

Teste sugerido:

```python
orig = pd.read_json(
    PASTA / "review_scenarios.jsonl",
    lines=True
)["label"]

print(pd.DataFrame({
    "original": orig,
    "traduzido": orig.map(trad_cenario)
}))
```

Verificar se:

- Todos os cenários foram traduzidos.
- Existem exatamente 11 traduções distintas.
- Nenhum cenário foi agrupado incorretamente.

## 9.6. Nuvens de palavras

O código possui suporte à biblioteca WordCloud.

Caso a biblioteca não esteja instalada, o sistema apresenta gráficos de frequência de palavras como alternativa.

Para ativar as nuvens:

```powershell
python -m pip install wordcloud
```

A exibição das nuvens na versão final deverá ser confirmada.

---

# 10. Análise de eventos

Objetivo: investigar a relação entre eventos da cidade e o desempenho hoteleiro.

## Indicadores analisados

- Ocupação.
- ADR.
- RevPAR.
- Receita.
- Demanda.

## Metodologia

Separar os registros em:

- Dias comuns.
- Dias com eventos.

Comparar os indicadores entre os dois grupos utilizando o campo `demand_event`.

A análise deverá utilizar a soma das receitas e das quantidades de quartos antes de calcular os indicadores agregados.

Os resultados devem ser interpretados como diferenças observadas, sem atribuir automaticamente todas as variações aos eventos.

**Status:** implementação relatada, aguardando validação dos resultados.

---

# 11. Projeção para 2029

Objetivo: elaborar estimativas condicionais de desempenho utilizando os dados históricos.

## Indicadores

- Ocupação.
- ADR.
- RevPAR.
- Receita.

## Cenários

- Otimista.
- Moderado.
- Pessimista.

## Requisitos

- Utilizar os dados históricos como referência.
- Apresentar as hipóteses utilizadas.
- Identificar claramente os valores projetados.
- Permitir a alteração das hipóteses, quando aplicável.
- Atualizar as hipóteses conforme os filtros.
- Explicar as limitações do método.

As projeções não devem ser apresentadas como previsões garantidas.

**Status:** implementação relatada, aguardando testes com diferentes hotéis e categorias.

---

# 12. Indicadores e fórmulas

## 12.1. Taxa de ocupação

Ocupação = Quartos vendidos ÷ Quartos disponíveis × 100

## 12.2. ADR — Average Daily Rate

ADR = Receita de hospedagem ÷ Quartos vendidos

Representa o valor médio cobrado por quarto vendido.

## 12.3. RevPAR — Revenue per Available Room

RevPAR = Receita de hospedagem ÷ Quartos disponíveis

Representa a receita média gerada por quarto disponível.

## 12.4. RGI — Revenue Generation Index

RGI = RevPAR do hotel ÷ RevPAR dos concorrentes × 100

- Acima de 100: desempenho superior.
- Igual a 100: desempenho equivalente.
- Abaixo de 100: desempenho inferior.

## 12.5. ARI — Average Rate Index

ARI = ADR do hotel ÷ ADR dos concorrentes × 100

## 12.6. MPI — Market Penetration Index

MPI = Ocupação do hotel ÷ Ocupação dos concorrentes × 100

## 12.7. MARS

Tarifa de referência de mercado apropriada ao hotel, fornecida pelo dataset.

## 12.8. Receita de hospedagem

Soma das receitas provenientes das diárias dos quartos.

## 12.9. Receita total bruta

Receita total = Receita de hospedagem + Receitas adicionais

## 12.10. Receita líquida

Receita líquida = Receita de hospedagem + Receitas adicionais − Comissões

## 12.11. Nota média

Nota média = Soma das notas ÷ Quantidade de avaliações

## 12.12. Avaliações positivas

Percentual de avaliações com notas 4 e 5.

## 12.13. Avaliações negativas

Percentual de avaliações com notas 1 e 2.

## 12.14. Correlação

Utilizar o coeficiente de correlação de Pearson.

O coeficiente varia entre -1 e 1.

- Próximo de 1: forte relação linear positiva.
- Próximo de -1: forte relação linear negativa.
- Próximo de 0: ausência de relação linear clara.

Correlação não comprova causalidade.

## 12.15. Regras de cálculo

- Somar os valores antes de calcular razões agregadas.
- Utilizar ponderações adequadas.
- Evitar divisões por zero.
- Tratar valores ausentes.
- Manter a consistência entre indicadores, gráficos e tabelas.
- Utilizar a moeda original do conjunto de dados.
- Identificar o período considerado.

---

# 13. Moeda e consistência financeira

O README original do dataset confirma que os valores financeiros estão em dólares americanos — USD.

Durante o desenvolvimento, foi identificado que uma versão do dashboard apresentava os valores em reais.

A correção consiste em utilizar US$ ou USD, sem alterar os valores numéricos originais.

Não deverá ser realizada conversão monetária sem documentação da taxa de câmbio utilizada.

Também foi identificada uma diferença entre receita de hospedagem e receita total. Os indicadores deverão apresentar nomes compatíveis com as fórmulas utilizadas.

---

# 14. Banco de dados

## 14.1. Objetivo

Organizar os dados em uma estrutura relacional e utilizar SQL para responder perguntas sobre o desempenho dos hotéis.

## 14.2. Tecnologia

SQLite, com apoio de Python e Pandas.

## 14.3. Tabelas principais

| Tabela | Finalidade |
|---|---|
| hotels | Cadastro dos hotéis |
| room_types | Tipos de quartos |
| daily_market | Registros diários |
| weekly_performance | Registros semanais |
| rate_decisions | Decisões de preços |
| reviews | Avaliações |
| review_scenarios | Cenários das avaliações |
| hotel_amenities | Comodidades individualizadas dos hotéis |

A tabela `hotel_amenities` é uma proposta de normalização acrescentada na versão 3.1.

## 14.4. Chaves primárias

| Tabela | Chave proposta |
|---|---|
| hotels | hotel_id |
| room_types | room_type_id |
| daily_market | hotel_id + date |
| weekly_performance | hotel_id + week_start |
| rate_decisions | decision_id |
| reviews | review_id |
| review_scenarios | scenario_id |
| hotel_amenities | hotel_id + amenity |

As chaves deverão ser verificadas quanto à unicidade antes da aplicação definitiva das restrições.

## 14.5. Chaves estrangeiras

O campo `hotel_id` conecta as tabelas de quartos, desempenho, decisões de preços, avaliações e comodidades à tabela `hotels`.

O campo `scenario_id` conecta `reviews` a `review_scenarios`.

Também deverá ser verificada a possibilidade de relacionar os registros semanais através da combinação `hotel_id` e `week_start`.

## 14.6. Diagrama entidade-relacionamento

Representação conceitual:

```mermaid
erDiagram
    HOTELS ||--o{ ROOM_TYPES : possui
    HOTELS ||--o{ DAILY_MARKET : registra
    HOTELS ||--o{ WEEKLY_PERFORMANCE : apresenta
    HOTELS ||--o{ RATE_DECISIONS : realiza
    HOTELS ||--o{ REVIEWS : recebe
    HOTELS ||--o{ HOTEL_AMENITIES : oferece
    REVIEW_SCENARIOS ||--o{ REVIEWS : classifica
```

O diagrama deverá representar as tabelas, chaves primárias, chaves estrangeiras e cardinalidades.

Já existe um arquivo de diagrama em Markdown no projeto, conforme os arquivos apresentados anteriormente. Sua atualização e correspondência com o banco deverão ser conferidas.

---

# 15. Normalização do banco de dados

## 15.1. Primeira forma normal — 1FN

A coluna `amenities` contém uma lista de comodidades em um único campo.

Para representar essas informações de forma relacional, foi proposta a criação da tabela `hotel_amenities`, contendo uma comodidade por registro.

Exemplo de implementação:

```sql
CREATE TABLE hotel_amenities (
    hotel_id TEXT NOT NULL,
    amenity TEXT NOT NULL,
    PRIMARY KEY (hotel_id, amenity),
    FOREIGN KEY (hotel_id)
        REFERENCES hotels(hotel_id)
);
```

Importação das comodidades:

```sql
INSERT INTO hotel_amenities (
    hotel_id,
    amenity
)
SELECT h.hotel_id, j.value
FROM hotels h, json_each(h.amenities) j;
```

O comando deverá ser testado com o formato efetivo da coluna `amenities`.

## 15.2. Redundância dos dados

A tabela `daily_market` repete informações como:

- hotel_name.
- tier.
- comp_set.

Essas informações também pertencem ao cadastro dos hotéis e, conforme a estrutura do dataset, podem depender apenas de `hotel_id`.

Manter essas colunas facilita determinadas consultas, mas gera redundância.

A decisão de manter os dados originais ou normalizar essas informações deverá ser documentada.

Não é adequado declarar que o banco está totalmente normalizado sem verificar suas dependências e restrições.

---

# 16. Integridade e qualidade dos dados

## 16.1. Objetivo

Garantir que os arquivos e o banco de dados apresentem informações consistentes.

## 16.2. Verificações necessárias

- Identificar valores ausentes.
- Identificar registros duplicados.
- Verificar chaves primárias.
- Verificar chaves estrangeiras.
- Conferir a quantidade de registros.
- Verificar valores fora dos limites esperados.
- Verificar a consistência dos indicadores.
- Identificar divisões por zero.
- Validar os relacionamentos entre tabelas.

## 16.3. Teste de quartos vendidos

```sql
SELECT COUNT(*) AS registros_invalidos
FROM daily_market
WHERE rooms_sold > rooms_available;
```

Resultado esperado: 0.

## 16.4. Teste das avaliações

```sql
SELECT COUNT(*) AS registros_invalidos
FROM reviews
WHERE rating NOT BETWEEN 1 AND 5;
```

Resultado esperado: 0.

## 16.5. Teste de registros duplicados

```sql
SELECT COUNT(*) AS grupos_duplicados
FROM (
    SELECT hotel_id, date
    FROM daily_market
    GROUP BY hotel_id, date
    HAVING COUNT(*) > 1
);
```

Resultado esperado: 0.

## 16.6. Teste de chaves estrangeiras

```sql
PRAGMA foreign_key_check;
```

Resultado esperado: nenhuma linha retornada.

Também será necessário verificar se as restrições foram efetivamente criadas e habilitadas na conexão do SQLite.

## 16.7. Tratamento de chaves duplicadas

Foi relatado que o script possui uma alternativa para criar tabelas sem determinadas restrições caso ocorram erros de integridade.

Essa alternativa permite continuar o carregamento, mas não garante que o banco esteja correto.

Quando houver chaves duplicadas:

1. Identificar os registros envolvidos.
2. Investigar a origem da duplicação.
3. Corrigir a definição da chave ou os dados, conforme necessário.
4. Recriar as restrições.
5. Executar novamente os testes de integridade.

## 16.8. Tratamento de arquivos ausentes

O sistema deverá verificar se a pasta `dados/` e os arquivos necessários existem.

Caso não existam, deverá apresentar uma mensagem amigável, evitando mostrar apenas um erro `FileNotFoundError`.

---

# 17. Consultas SQL

As consultas devem demonstrar a utilização dos conhecimentos de banco de dados adquiridos no curso.

## Consultas planejadas

| Consulta | Objetivo |
|---|---|
| 1 | Comparar hotéis por RevPAR |
| 2 | Analisar ocupação por categoria |
| 3 | Comparar receitas dos hotéis |
| 4 | Identificar notas médias |
| 5 | Contabilizar avaliações por hotel |
| 6 | Avaliar estratégias de preços |
| 7 | Comparar resultados de 2027 e 2028 |
| 8 | Identificar motivos de avaliações negativas |
| 9 | Comparar eventos e dias comuns |

A lista representa o planejamento. Os títulos e a numeração deverão ser reconciliados com o arquivo `Consulta.sql` efetivamente desenvolvido.

## 17.1. Consulta 9 — Eventos × dias comuns

```sql
SELECT
    CASE
        WHEN demand_event IS NULL
        OR TRIM(demand_event) = ''
        THEN 'Dia comum'
        ELSE 'Dia de evento'
    END AS tipo_de_dia,

    COUNT(*) AS hotel_dias,

    ROUND(
        100.0 * SUM(rooms_sold)
        / NULLIF(SUM(rooms_available), 0),
        1
    ) AS ocupacao_pct,

    ROUND(
        SUM(room_revenue)
        / NULLIF(SUM(rooms_available), 0),
        2
    ) AS revpar

FROM daily_market
GROUP BY tipo_de_dia
ORDER BY tipo_de_dia;
```

## 17.2. Conceitos utilizados

- SELECT.
- FROM.
- WHERE.
- ORDER BY.
- GROUP BY.
- HAVING.
- JOIN.
- COUNT.
- SUM.
- AVG.
- CASE.
- ROUND.
- Chaves primárias.
- Chaves estrangeiras.
- Relacionamentos.
- Normalização.

## 17.3. Entregáveis do banco

- Script de criação do banco.
- Arquivo SQLite.
- Arquivo de consultas SQL.
- Diagrama entidade-relacionamento.
- Notebook `03_banco.ipynb`.
- Resultados das consultas.
- Testes de integridade.
- Explicações e conclusões.

**Status:** banco, consultas e diagrama desenvolvidos ou apresentados anteriormente, aguardando validação final e confirmação do notebook.

---

# 18. Etapa 1 — Exploração dos dados

**Objetivo:** compreender a estrutura, o conteúdo e a qualidade dos dados.

**Arquivo sugerido:** `01_exploracao.ipynb`.

## Atividades

- [ ] Carregar os sete arquivos JSONL.
- [ ] Identificar linhas e colunas.
- [ ] Mostrar os primeiros registros.
- [ ] Identificar tipos de dados.
- [ ] Verificar valores ausentes.
- [ ] Verificar registros duplicados.
- [ ] Identificar os relacionamentos.
- [ ] Criar uma função reutilizável.
- [ ] Escrever as conclusões.

## Comandos

- `pd.read_json()`
- `head()`
- `shape`
- `info()`
- `describe()`
- `isnull().sum()`
- `duplicated().sum()`

## Perguntas

1. Quantos registros existem em cada arquivo?
2. Quais informações cada arquivo contém?
3. Existem dados
