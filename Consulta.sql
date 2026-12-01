-- Port Alder Analytics - consultas SQL (SQLite)
-- Regra de cálculo do PRD: SOMAR primeiro e DIVIDIR depois.
-- Ocupação = vendidos / disponíveis | ADR = receita / vendidos | RevPAR = receita / disponíveis
-- RGI = RevPAR do hotel / RevPAR dos concorrentes x 100
-- Valores em US$ (moeda original do dataset). Dados fictícios.

-- Consulta 1: Ranking de hotéis por RevPAR (com ocupação, ADR e RGI)
SELECT
    hotel_name AS hotel,
    tier AS categoria,
    ROUND(100.0 * SUM(rooms_sold) / SUM(rooms_available), 1) AS ocupacao_pct,
    ROUND(SUM(room_revenue) / SUM(rooms_sold), 2) AS adr,
    ROUND(SUM(room_revenue) / SUM(rooms_available), 2) AS revpar,
    ROUND(100.0 * SUM(room_revenue) / SUM(comp_set_revpar * rooms_available), 1) AS rgi
FROM daily_market
GROUP BY hotel_name, tier
ORDER BY revpar DESC;

-- Consulta 2: Ocupação média por categoria de hotel
SELECT
    tier AS categoria,
    COUNT(DISTINCT hotel_name) AS hoteis,
    ROUND(100.0 * SUM(rooms_sold) / SUM(rooms_available), 1) AS ocupacao_pct,
    ROUND(SUM(room_revenue) / SUM(rooms_sold), 2) AS adr,
    ROUND(SUM(room_revenue) / SUM(rooms_available), 2) AS revpar
FROM daily_market
GROUP BY tier
ORDER BY ocupacao_pct DESC;

-- Consulta 3: Receita de hospedagem por ano
SELECT
    year AS ano,
    ROUND(SUM(room_revenue), 0) AS receita_hospedagem,
    ROUND(100.0 * SUM(rooms_sold) / SUM(rooms_available), 1) AS ocupacao_pct,
    ROUND(SUM(room_revenue) / SUM(rooms_sold), 2) AS adr,
    ROUND(SUM(room_revenue) / SUM(rooms_available), 2) AS revpar
FROM daily_market
GROUP BY year
ORDER BY year;

-- Consulta 4: Distribuição das avaliações (quantas notas de 1 a 5)
SELECT
    rating AS nota,
    COUNT(*) AS avaliacoes,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS percentual
FROM reviews
GROUP BY rating
ORDER BY rating;

-- Consulta 5: Nota média por hotel (com percentual que voltaria)
SELECT
    h.name AS hotel,
    h.tier AS categoria,
    COUNT(*) AS avaliacoes,
    ROUND(AVG(r.rating), 2) AS nota_media,
    ROUND(100.0 * AVG(r.would_return), 1) AS voltariam_pct
FROM reviews AS r
JOIN hotels AS h ON h.hotel_id = r.hotel_id
GROUP BY h.hotel_id, h.name, h.tier
ORDER BY nota_media DESC;

-- Consulta 6: Resultado das decisões de preço, por tipo de ação
SELECT
    action AS acao,
    COUNT(*) AS decisoes,
    ROUND(AVG(realised_uplift_pct), 2) AS variacao_media_revpar_pct,
    ROUND(100.0 * SUM(outcome = 'better') / COUNT(*), 1) AS melhor_pct,
    ROUND(100.0 * SUM(outcome = 'in line') / COUNT(*), 1) AS no_esperado_pct,
    ROUND(100.0 * SUM(outcome = 'worse') / COUNT(*), 1) AS pior_pct
FROM rate_decisions
GROUP BY action
ORDER BY decisoes DESC;

-- Consulta 7: Nota média x RevPAR por hotel (liga avaliações e finanças)
SELECT
    f.hotel,
    ROUND(f.revpar, 2) AS revpar,
    ROUND(n.nota_media, 2) AS nota_media
FROM (
    SELECT hotel_name AS hotel,
           SUM(room_revenue) / SUM(rooms_available) AS revpar
    FROM daily_market
    GROUP BY hotel_name
) AS f
JOIN (
    SELECT h.name AS hotel, AVG(r.rating) AS nota_media
    FROM reviews AS r
    JOIN hotels AS h ON h.hotel_id = r.hotel_id
    GROUP BY h.name
) AS n ON n.hotel = f.hotel
ORDER BY n.nota_media DESC;

-- Consulta 8: Decisões de preço por categoria (distância média do MARS)
SELECT
    h.tier AS categoria,
    COUNT(*) AS decisoes,
    ROUND(AVG(d.rate_gap_pct), 2) AS distancia_media_mars_pct,
    ROUND(AVG(d.realised_uplift_pct), 2) AS variacao_media_revpar_pct
FROM rate_decisions AS d
JOIN hotels AS h ON h.hotel_id = d.hotel_id
GROUP BY h.tier
ORDER BY decisoes DESC;
