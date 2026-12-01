

PRD — Port Alder Analytics
Documento de Requisitos do Produto
Versão: 3.1 (atualizada)
Data de atualização: 01/12/2026
Status: painel em Python funcionando após correção do caminho dos dados; banco SQLite e consultas preparados, com validação pendente; diário de bordo concluído; organização da entrega no GitHub em andamento.
Projeto: Dashboard de Análise Hoteleira
Curso: LabEduc — Projeto Final de Ciência de Dados
Esta versão mantém a consolidação anterior e registra os avanços de 28/11 a 01/12/2026. O histórico das versões anteriores está na seção 18.

1. Visão geral
O Port Alder Analytics é um dashboard web interativo, feito em Python (Streamlit), para analisar o desempenho de 14 hotéis da cidade fictícia de Port Alder, com dados sintéticos de 2027 e 2028.
Ele é destinado à associação de hoteleiros da cidade: permite consultar indicadores financeiros, comparar hotéis, avaliar estratégias de preço e entender a satisfação dos hóspedes. É o trabalho final do curso e aplica programação, estatística, banco de dados e visualização de dados.

2. Problema e perguntas centrais
Os hotéis têm dados de ocupação, receita, tarifas e avaliações, mas analisá-los separadamente dificulta enxergar problemas e oportunidades. O painel reúne tudo em um só lugar, de forma rápida, visual e compreensível.

Desempenho: como cada hotel se sai em comparação com os concorrentes?
Preços: as decisões semanais de mudança de tarifa estão dando resultado?
Avaliações: a satisfação dos hóspedes acompanha o desempenho financeiro?
3. Público-alvo e decisões que o painel apoia
Gestores e gerentes de hotéis, a associação de hoteleiros de Port Alder e profissionais que decidem preços. O painel deve ser compreensível mesmo para quem não programa, e por isso tem frases de resumo, textos de ajuda e um glossário.
Três decisões que o painel ajuda a tomar (sugestão a confirmar, pois o enunciado pede que o público e as decisões sejam definidos):

Quais hotéis precisam de atenção (RGI abaixo de 100).
Manter, subir ou baixar o preço (preço cobrado contra a tarifa de referência e resultado das decisões anteriores).
Onde melhorar a experiência do hóspede (notas, critérios de qualidade e comentários).
4. O que o trabalho pede (enunciado oficial do LabEduc)
Fonte: https://github.com/labeduc/trabalho-final/blob/main/docs/enunciado-trabalho-final.md

Etapa	Entregável	Peso	Situação
1. Exploração dos dados	Notebook 01_exploracao executado	10%	Parcial. O explorar.py foi executado (formatos, tipos e valores ausentes). Faltam o notebook, a comparação com o README, a transformação da coluna de listas (amenities) e uma função própria.
2. Análise estatística	Notebook ou planilha com conclusões (1 página)	15%	Parcial, só no painel. Faltam impacto dos eventos, dias da semana, variação da diária por categoria, correlações por categoria, notas parciais e a projeção para 2029.
3. Banco de dados e SQL	Diagrama ER, banco SQLite ou DuckDB e notebook de consultas	15%	Em andamento. Foram preparados banco.py, arquivo de consultas SQL e diagrama ER. Falta confirmar a execução completa e preparar o notebook de consultas exigido.
4. Visualização de dados	Notebook com pelo menos 8 gráficos, executado, com justificativa e conclusão por gráfico	20%	Os 8 tipos de gráfico existem no painel. Falta o notebook.
5. Painel interativo	Pasta dashboard/ com HTML, CSS, JavaScript e arquivo de dados, abrindo sem instalação	20%	Painel em Python funcionando após ajuste do caminho para dados/. O formato é diferente do pedido (seção 5).
6. Documentação e apresentação	Diário de campo, relatório executivo (até 2 páginas) e apresentação de 3 a 5 minutos	20%	Em andamento. Diário de bordo concluído, PRDs atualizados e README preparado. Faltam confirmar o relatório executivo, a apresentação final e a organização da entrega no GitHub.
Os notebooks devem ser entregues já executados. Os pesos seguem o enunciado e vale reconferi-los com o professor.

5. Decisão de formato do painel
Decisão do aluno: o site será feito só em Python (Streamlit).
Risco: o enunciado pede uma pasta dashboard/ em HTML, CSS e JavaScript que abra no navegador sem nenhuma instalação. O Streamlit depende de um servidor Python, então a entrega pode não ser aceita nesse formato.
Mitigação: (a) confirmar com o professor se o Streamlit é aceito; (b) publicar o painel no Streamlit Community Cloud, que oferece um link aberto no navegador a partir de um repositório do GitHub; (c) entregar o repositório com requirements.txt e README.md.
O esqueleto em HTML, CSS e JavaScript criado no início (dashboard/) usa dados de exemplo e está fora do foco. Fica como alternativa, caso o professor exija o formato web puro.
6. Dados do projeto
6.1. Fonte e avisos
Fonte: https://www.kaggle.com/datasets/crissymoon/nice-rooms-hotel-revenue-rate-intelligence
O conjunto é sintético (licença CC BY 4.0, conforme o enunciado): hotéis, hóspedes e avaliações foram gerados por simulação. Moeda: ainda não foi conferida. O painel exibe R$ por escolha do aluno (constante MOEDA), e uma revisão externa afirmou que os valores são em dólar. Conferir no README.md do dataset.

6.2. Arquivos
Arquivo	Linhas	Colunas	Conteúdo	Usado no painel
hotels.jsonl	14	17	Cadastro: hotel_id, name, tier, rooms, comp_set...	Sim (nome e categoria)
room_types.jsonl	42	10	Tipos de quarto por hotel	Não
daily_market.jsonl	10.192	56	Um registro por hotel por dia: ocupação, ADR, receita, RevPAR, RGI, ARI, MPI, MARS	Sim
weekly_performance.jsonl	1.456	41	Um registro por hotel por semana	Não
rate_decisions.jsonl	1.442	24	Decisões semanais de preço e resultado realizado	Sim
reviews.jsonl	12.077	26	Avaliações: nota, texto, cenário, canal, segmento, sentimento e seis critérios	Sim
review_scenarios.jsonl	11	7	Cenários de avaliação	Sim
Arquivos de apoio na pasta: README.md (documentação do dataset) e três notebooks do autor (01-market-and-mars, 02-reviews-and-scenarios, 03-horizon-projection).

6.3. Relações e qualidade
hotel_id liga hotels, room_types, daily_market, weekly_performance, rate_decisions e reviews. scenario_id liga reviews a review_scenarios.
daily_market: 10.192 = 14 hotéis × 728 dias, a partir de 04/01/2027. weekly_performance: 1.456 = 14 × 104 semanas.
Valores ausentes: nenhum nos arquivos principais. Em weekly_performance, flow_through tem 728 e mean_rating, positive_share, sentiment_index e response_rate têm 27 cada (semanas sem avaliações). Em reviews, response_hours tem 3.769 (avaliações sem resposta do hotel, leitura provável).
Valores vistos nas colunas de texto: ação (hold, lower, raise) e resultado (better, in line, worse).
6.4. Pontos a verificar
O README.md do dataset ainda não foi lido: moeda, definição do MARS e do RGI e ponderação das métricas dos concorrentes.
rooms_available e available_rooms parecem duplicadas (o painel usa rooms_available).
rate_decisions tem 14 linhas a menos que weekly_performance (uma semana).
current_adr e mars_rate de rate_decisions não coincidem com os do daily_market para o mesmo hotel e semana (H01, 04/01/2027: 187,76 e 184,54 contra 167,38 e 166,46). O rate_gap_pct parece vir da base diária.
7. Indicadores e fórmulas
Indicador	Fórmula	Colunas
Receita de hospedagem	soma da receita das diárias (não inclui receitas extras)	room_revenue
Ocupação	quartos vendidos ÷ quartos disponíveis	rooms_sold, rooms_available
Diária média (ADR)	receita ÷ quartos vendidos	room_revenue, rooms_sold
Receita por quarto (RevPAR)	receita ÷ quartos disponíveis	room_revenue, rooms_available
RGI	RevPAR do hotel ÷ RevPAR dos concorrentes × 100	revpar, comp_set_revpar
ARI e MPI	índice de preço e índice de ocupação contra os concorrentes (100 = igual). RGI = ARI × MPI ÷ 100	ari, mpi
Nota média	média das notas de 1 a 5	rating
Regra de ouro: somar primeiro e dividir depois. Nunca tirar a média das médias: um hotel de 54 quartos pesaria igual a um de 212. Exemplo: hotel A com 100 quartos e 50% de ocupação e hotel B com 10 quartos e 90%. A média das médias dá 70% (errado); somando antes, (50 + 9) ÷ 110 = 53,6% (certo).
Verificação com uma linha real (hotel H01, 04/01/2027): 95 ÷ 168 = 0,5655 (ocupação); 15.901,10 ÷ 95 = 167,38 (ADR); 15.901,10 ÷ 168 = 94,65 (RevPAR); 94,65 ÷ 91,72 × 100 = 103,19 (RGI); 101,42 × 101,75 ÷ 100 = 103,19 (ARI × MPI ÷ 100). Todos batem com o dataset.
Atenção do enunciado: as métricas dos concorrentes são ponderadas. O painel usa as colunas ari e mpi do próprio dataset, ponderadas pelos quartos, e mostra a diferença entre ARI × MPI ÷ 100 e o RGI como conferência.

8. Estrutura do painel (Streamlit)
Seção	O que mostra
Visão geral	Frase de resumo; seis cartões (receita de hospedagem, ocupação, ADR, RevPAR, RGI e nota média) com texto de ajuda; RevPAR por hotel; ocupação mês a mês com seletor “Todos juntos” ou “Cada hotel” (linhas por ano ou mapa de calor hotel × mês); tabela ano contra ano.
Desempenho dos hotéis	Frase de resumo; RGI por hotel (barras horizontais, linha em 100); ocupação por hotel; mapa de posicionamento em quadrantes (índice de preço × índice de ocupação); ranking ordenado por RGI, com estrelas.
Estratégias de preços	Frase de resumo; três cartões; preço cobrado × tarifa de referência (MARS) em média semanal; distância do MARS em histograma (todos juntos ou por categoria); resultado das decisões por tipo de ação; diária média × ocupação (bolhas = RevPAR); variação média do RevPAR por ação.
Avaliações dos hóspedes	Frase de resumo; seis cartões; comentários em balões (filtros por nota, sentimento e cenário, de 6 a 48 por vez); estrelas por hotel; notas por hotel em barras empilhadas; motivos por sentimento; mapa de calor dos critérios; fluxo (Sankey) do cenário até a nota; nuvens de palavras positivas e negativas; nota média por mês e por tipo de hóspede; nota × RevPAR com correlação.
Elementos comuns: faixa de título com a pergunta da seção; glossário na barra lateral; aviso de dados fictícios na barra lateral e rodapé com a fonte dos dados; títulos de gráfico que dizem de quais hotéis são; aviso quando o filtro não deixa nenhum registro.

9. Filtros e comportamento
Filtro	Situação
Hotel	Implementado (seleção múltipla; vazio = todos)
Categoria	Implementado (coluna tier)
Ano	Implementado
Período	Implementado (barra deslizante com data inicial e final)
Tipo de quarto	Não aplicado. O daily_market é por hotel, e só reviews e room_types têm tipo de quarto. Decisão pendente: aplicar só às avaliações ou retirar do escopo
Comportamento: ao escolher um filtro, indicadores, gráficos, tabelas e a frase “Em resumo” são atualizados ao mesmo tempo. Quando o filtro não deixa nenhum registro, o painel mostra um aviso (o rodapé continua visível) em vez de quebrar.

10. Identidade visual
Cor	Código	Uso
Marrom escuro (PRD)	#321A1D	Referência original; hoje o fundo é um tom mais escuro (#241214)
Vinho (PRD)	#86272B	Degradês
Vermelho suave (PRD)	#B5484C	Degradês e etiquetas
Bege (PRD)	#F5F0E5	Texto e campos de seleção
Coral	#E4605C	Barras e linhas principais (mais vivo, para dar contraste no escuro)
Rosa claro	#F2B8A8	Séries secundárias
Areia	#C9A66B	Neutro: “dentro do esperado” e sentimento misto
Verde	#5FB08A	Positivo e “melhor”
Cartões	rgba(46,22,25,.92)	Fundo próprio dos cartões
Estilo: tema escuro inspirado em três referências visuais enviadas pelo aluno: um painel de jogos (fundo vinho, cantos arredondados, faixa de destaque em degradê), o painel Linksy (fundo com brilho vermelho, cartões de vidro, números rosados) e cartões de avaliação em balão (balão branco, avatar, nome e estrelas vermelhas, fundo escuro com pontilhado vermelho). Só o estilo é aproveitado, nenhuma arte ou conteúdo das imagens.
Referências do início do projeto: Hospedin (indicadores hoteleiros), Shadcn UI Kit (estrutura do painel), vídeo da Asimov Academy (Streamlit, Pandas e Plotly) e o enunciado do LabEduc.
Cores com sentido: verde = melhor ou positivo; areia = dentro do esperado ou misto; vermelho = pior ou negativo.
Estrelas: escala de 0 a 5, arredondada para a estrela inteira mais próxima (4,5 vira 5). A nota aparece ao lado com duas casas decimais, para que 3,45 e 3,55 não pareçam iguais.
Legibilidade: o CSS não depende do tema do Streamlit (cada cartão tem fundo próprio e as cores do texto são forçadas). O iniciar.bat abre o painel com o tema escuro; as tabelas do Streamlit só ficam escuras com esse tema.
O menu lateral usa os botões de seleção do Streamlit. Ícones no menu ficam como melhoria opcional.
11. Tecnologias e execução
Python 3.13 e VS Code.
Pandas: leitura (pd.read_json(..., lines=True)), junção e agregação.
Plotly Express e graph_objects: gráficos interativos.
Streamlit: o painel.
wordcloud (opcional): nuvens de palavras. Sem ela, o painel mostra barras com as palavras mais citadas.
SQLite: banco relacional da Etapa 3, com script Python de importação dos sete arquivos JSONL e oito consultas SQL preparadas. Execução integral ainda não confirmada. Google Colab: notebooks.
Como executar: python -m pip install -r requirements.txt e depois python -m streamlit run dashboard.py, ou dois cliques em iniciar.bat. Se a biblioteca wordcloud falhar ao instalar, apagar a linha dela do requirements.txt. O painel não usa fontes da internet.
Como publicar (link para entregar): criar um repositório no GitHub com dashboard.py, requirements.txt, a pasta .streamlit e a pasta dados/ com os arquivos .jsonl (cerca de 21 MB); entrar em share.streamlit.io com a conta do GitHub, escolher Create app, indicar o repositório e o arquivo dashboard.py e clicar em Deploy.
12. Arquivos do projeto
Arquivo ou pasta	Descrição	Situação
explorar.py	Diagnóstico dos 7 arquivos de dados	Executado
dashboard_python/dashboard.py	O painel	Em uso; caminho de dados corrigido e funcionamento confirmado em 30/11
dashboard_python/requirements.txt	Bibliotecas	Criado
dashboard_python/README.md	Instruções, aviso de dados sintéticos e como publicar	Preparado; conferir autoria e versão final
dashboard_python/iniciar.bat	Atalho do Windows com o tema escuro	Criado
dashboard_python/.streamlit/config.toml	Tema escuro	Criado
dashboard/	Esqueleto em HTML, CSS e JavaScript com dados de exemplo	Fora do foco
prototipo_python/	Primeira versão, com dados inventados	Obsoleto
Roteiro da apresentação e explicação do código	Roteiro, passos do código e perguntas do professor: https://claude.ai/artifact/Bg3xc2dXfT86HTRqJfPzch	Criado
Os sete arquivos .jsonl agora ficam na pasta dados/. O caminho do dashboard foi corrigido em 30/11/2026 e o funcionamento foi confirmado pela aluna. O banco também deve localizar essa pasta corretamente; a execução completa ainda precisa ser confirmada.
Arquivos acrescentados e organização da entrega:

banco.py: script de criação e importação do banco SQLite.
Consulta.sql: arquivo de oito consultas SQL; sugere-se padronizar o nome para consultas.sql e ajustar a referência no script, se necessário.
diagrama.md: representação das relações entre as tabelas.
port_alder.db e resultados_consultas.txt: saídas esperadas após executar banco.py; geração ainda não confirmada.
README.md: documentação geral do projeto, prevista na raiz do repositório.
diario_de_bordo.md, PRD_ChatGPT.md e PRD_Claude.md: documentação do desenvolvimento e registro do uso das duas IAs.
GitHub: organização e envio em andamento pelo site, pois houve dificuldade com GitHub Desktop. Não há confirmação de publicação completa.
Estrutura recomendada para a entrega (ajustar os caminhos dos scripts se forem movidos): dados/, banco/, dashboard/, notebooks/ e documentacao/, além do README.md e requirements.txt nos locais adequados. A estrutura final do repositório ainda precisa ser conferida.
13. Requisitos mínimos do painel (Etapa 5)
Requisito	Situação
Pelo menos 4 indicadores calculados	Atendido (são 6)
Pelo menos 3 gráficos	Atendido (Plotly; o enunciado cita a biblioteca vista no Módulo 9, a confirmar)
Tabela gerada dos dados	Atendido
Filtro que atualiza tudo ao mesmo tempo	Atendido (hotel, categoria, ano e período)
Layout para computador e celular	Não testado. O Streamlit reorganiza as colunas, mas ninguém conferiu
Mensagem quando não há dados	Atendido
Fonte dos dados e aviso de dataset sintético no rodapé	Atendido
Abrir sem instalação	Não atendido pelo Streamlit; depende de publicar o link
Dois indicadores batendo com o notebook	Pendente
Console do navegador sem erros	Pendente. Um erro removeChild apareceu uma vez; hipótese: tradução automática do navegador (os blocos em HTML têm translate="no"); não confirmado
14. Visualizações (Etapa 4)
#	Gráfico pedido	Situação no painel
1	Barras por categoria (ocupação, diária e RevPAR)	Parcial: há barras por hotel; falta a comparação por categoria
2	Linhas de ocupação e diária em dois anos, com eventos	Parcial: há ocupação mensal e preço semanal; os eventos não aparecem
3	Dispersão com quadrantes	Feito (conferir a ponderação no README)
4	Histograma do desvio do MARS por hotel ou categoria	Feito (por categoria)
5	Distribuição das avaliações e dos cenários	Feito
6	Sankey	Feito (cenário até a nota)
7	Nuvens de palavras	Código pronto; depende de instalar o wordcloud; sem ele, aparecem barras
8	Dispersão interativa	Feito (bolhas com informações ao passar o mouse)
Extra: mapas de calor. O entregável da etapa é o notebook executado, com justificativa e conclusão por gráfico, que ainda não foi feito.

15. Pendências e riscos
Prioridade	Pendência	Ação
Alta	Etapa 3 (banco de dados) preparada, validação pendente	Executar banco.py, conferir sete tabelas e oito consultas, revisar diagrama e preparar notebook de consultas.
Alta	Notebooks 01, 02 e 04 não entregues	Reaproveitar o código do painel
Alta	O formato Streamlit pode não ser aceito	Confirmar com o professor; publicar no Streamlit Community Cloud
Alta	Relatório executivo, apresentação e organização no GitHub	Diário de bordo concluído; usar o roteiro e preencher o relatório com números verificados do painel.
Média	Impacto dos eventos e projeção para 2029 não existem	Fazer no notebook 02 e, se quiser, em uma seção do painel
Média	README do dataset não lido (moeda, MARS, RGI, ponderação)	Ler e conferir os valores
Média	Comparação por categoria de ocupação, diária e RevPAR	Acrescentar um gráfico
Média	Filtro de tipo de quarto	Decidir (seção 9)
Média	Teste no celular	Testar depois de publicar
Média	Nuvens de palavras e aparência com dados reais	Instalar o wordcloud e conferir na tela
Baixa	Opcionais: menu com ícones, ícones nos cartões, seção de recomendações, página “Sobre o projeto” e tradução das categorias (luxury, upscale...)	A critério do aluno
Baixa	Coluna “Voltariam (%)” com ponto decimal (limite do Streamlit)	Aceitar
Sobre os testes: inicialmente a lógica foi testada com dados simulados. Em 30/11, a mudança dos JSONL para dados/ provocou erro de localização; o caminho foi corrigido e a aluna confirmou que o dashboard voltou a funcionar. Isso não comprova todos os indicadores, o layout móvel ou a execução do banco SQLite.

16. Próximos passos
Ler o README.md do dataset e confirmar moeda, MARS, RGI e ponderação.
Confirmar com o professor se o painel em Streamlit é aceito.
Fazer o notebook 01_exploracao (executado).
Fazer o notebook 02_estatistica, incluindo eventos e a projeção para 2029.
Validar o banco SQLite já preparado, executar as consultas e documentar seus resultados no notebook.
Fazer o notebook 04_visualizacao, reaproveitando os gráficos do painel.
Publicar o painel, testar no celular e conferir dois indicadores contra o notebook.
Finalizar relatório executivo e apresentação; organizar README, diário de bordo e PRDs no GitHub, preservando as pastas.
17. Documentação e apresentação
Diário de campo (concluído pela aluna; conferir limite de 1 a 2 páginas exigido): três prompts úteis e por que funcionaram (por exemplo, colar a saída do explorar.py, enviar um print do problema e pedir o plano antes de mudar o código); um erro da IA corrigido (o tema escuro com texto ilegível, que só tinha sido testado na lógica dos dados); um aprendizado (somar antes de dividir). Escrever com as próprias palavras.
Relatório executivo (até 2 páginas): contexto em poucas linhas; resposta às três perguntas com dois ou três números do painel final; limitações (dados sintéticos, correlação não prova causa, só 14 hotéis, comparação sempre dentro da mesma categoria); decisões recomendadas.
Apresentação (3 a 5 minutos): demonstrar o painel e explicar o código em quatro ideias (carregar e juntar, somar antes de dividir, filtros que viram tabelas filtradas, gráfico = agregação + Plotly). O roteiro está no documento da seção 12.
Não citar nenhum número que não esteja visível no painel.
18. Registro de decisões
Versão	Data	Principais decisões
1.0	17/11/2026	Nome, objetivo (14 hotéis), referências, paleta vinho e bege, quatro seções, KPIs, estrelas na tabela, tecnologias (Python e HTML com Chart.js)
1.1 e 1.2	17/11/2026	Esqueleto em HTML; protótipo em Streamlit; exploração dos 7 arquivos; fórmulas conferidas; regra das estrelas; filtro de tipo de quarto só nas avaliações; análise de avaliações ampliada (comentários, critérios, correlação)
1.3 e 1.4	17/11/2026	Tema escuro a partir de referências visuais; correção do texto ilegível com cores forçadas por CSS
1.5 a 1.7	17/11/2026	Avaliações em balões; período em barra deslizante; valores em R$; resumos, ajudas e glossário; títulos com escopo; ocupação “cada hotel”; notas por hotel; faixa de título sem pílula; legendas sem sobreposição
1.8 e 1.9	24/11/2026	Conferência do enunciado oficial; decisão de fazer o painel só em Python, com risco e mitigação (Community Cloud)
2.0	24/11/2026	Rodapé com fonte e aviso; quadrantes; histograma por categoria; Sankey; nuvens com plano B; README e requirements; sem fonte da internet
2.1 a 2.4	24/11/2026	CSS independente do tema; iniciar.bat; espaçamento dos gráficos; Sankey escuro; “Receita de hospedagem”; filtros em português; estrelas com duas casas; barras horizontais; cores e nomes dos resultados das decisões
3.0	28/11/2026	Reescrita consolidada do PRD
3.1	01/12/2026	Diário de bordo concluído; documentação e PRDs organizados; preparação do banco SQLite, diagrama ER e oito consultas SQL; transferência dos JSONL para dados/; correção do caminho do dashboard confirmada em 30/11; preparação da entrega pelo GitHub.
Observação: números vistos em prints e protótipos são ilustrativos até serem conferidos no painel final.

Protocolo de atualização
Atualizar este PRD ao fim de cada sessão: aumentar a versão, registrar a mudança na seção 18 e atualizar as seções 4, 13, 14 e 15.
Objetivo da próxima atualização: registrar a execução do banco e das consultas, a leitura do README do dataset (moeda, MARS e RGI), a resposta do professor sobre o formato, a validação dos indicadores e a conclusão da entrega no GitHub.
