**Diário de Bordo — Port Alder Analytics**

**Estudante:** Eduarda Weber Scheffer 

**Curso:** Ciência de Dados — LabEduc 

**Projeto:** Port Alder Analytics — Inteligência Hoteleira 

**Período de desenvolvimento:** 14 a 29 de novembro de 2026 

**Processo de desenvolvimento**

**Planejamento e pesquisa - 14/11/26** 

No início, procurei entender a proposta do trabalho, identificar as informações disponíveis e definir quais perguntas que precisavam ser respondidas. O objetivo do projeto foi desenvolver um dashboard interativo que permitisse analisar o desempenho de 14 hotéis fictícios da cidade de Port Alder, suas estratégias de preços e as avaliações dos hóspedes.  

Para compreender melhor como funcionava um dashboard hoteleiro, utilizei o site Hospedin como referência de indicadores, o Shadcn UI Kit como inspiração visual e um vídeo da Asimov Academy para aprender sobre o desenvolvimento de dashboards em Python.  

Durante o desenvolvimento, utilizei duas ferramentas de inteligência artificial: o ChatGPT, principalmente para planejamento, pesquisa, esclarecimento de dúvidas e revisão, e o Claude, para auxiliar na criação e atualização do código. 

Prompt utilizado no ChatGPT: "Estou desenvolvendo um dashboard para analisar o desempenho de 14 hotéis fictícios da cidade de Port Alder. Com base no vídeo: https://youtu.be/P6E_Kts9pxE?si=jbno4FoO74KyRrmx , gostaria de entender como utilizar Python, Pandas, Streamlit e Plotly Express para desenvolver meu projeto. Explique quais ferramentas serão necessárias, como organizar o código e quais etapas devo seguir, considerando que ainda estou aprendendo programação."  

A partir das pesquisas e das conversas com a IA, defini as principais ferramentas, os objetivos do projeto e as funcionalidades desejadas. 

**Exploração dos dados - 15/11/2026** 

Passei então a analisar os sete arquivos JSONL fornecidos, levantando dados sobre hotéis, tipos de quartos, receitas, ocupações, decisões de preços e avaliações dos hóspedes. Como as informações estavam dispersas em diversos arquivos, tornou-se necessário estruturar os dados para agilizar a análise. 

Prompts utilizados no ChatGPT: " Chat pode criar uma planilha de cada hotel, organizada por cada categoria que tem, para conseguir visualizar o que tem cada pasta? " 

Com essas conversas foram analisadas as dimensões dos arquivos, os tipos de informações, os valores ausentes e os relacionamentos entre os dados. Consegui compreender melhor a organização dos dados. 

Uma descoberta importante foi a existência de 12.077 avaliações com notas, comentários e sentimentos, o que possibilitou ampliar a análise da satisfação dos hóspedes. 

**Preparação no VS Code para começar a programar - 16/11/2026** 

Comecei a preparar o VS Code, conhecendo ferramentas necessárias para trabalhar com os dados. 

Encontrei dificuldades na instalação das bibliotecas e na execução dos códigos Python. 

Prompt utilizado no ChatGPT: "Como posso instalar e configurar as bibliotecas Pandas, Streamlit e Plotly no VS Code para desenvolver meu dashboard em Python?"  

Com apoio da IA, aprendi a instalar bibliotecas pelo terminal e terminei a preparação do ambiente para construir o dashboard. 

Durante essa etapa, também foram verificadas as fórmulas dos indicadores financeiros e criada a primeira documentação do projeto, o PRD com o ChatGPT. 

**Programação e construção do dashboard – 17/11/2026** 

Após realizar o planejamento, conhecer os dados disponíveis e preparar o ambiente de programação com o auxílio do ChatGPT, comecei a utilizar o Claude para auxiliar no desenvolvimento do código. 

Inicialmente, apresentei as informações que havia reunido durante as etapas anteriores, incluindo os arquivos de dados, os objetivos do projeto, as funcionalidades desejadas e as referências visuais. 

Primeiro prompt utilizado no Claude: "Preciso da sua ajuda para começar a desenvolver um dashboard. Já organizei as informações, os objetivos e os requisitos do projeto, mas ainda tenho dúvidas sobre como iniciar a programação. Gostaria que você me orientasse durante o desenvolvimento, explicando cada etapa, o funcionamento do código e o motivo das escolhas realizadas, para que eu consiga compreender e acompanhar todo o processo. " 

Segundo prompt utilizado no Claude: "Esses são os arquivos e as informações que tenho disponíveis para desenvolver o dashboard hoteleiro. Analise os dados fornecidos e utilize essas informações para desenvolver o código, considerando os indicadores, gráficos e funcionalidades definidos durante o planejamento. " 

Minha intenção não era apenas receber um código pronto, mas também compreender seu funcionamento e o motivo das escolhas realizadas.  

A partir dessas conversas, foram desenvolvidos os primeiros protótipos do dashboard. Inicialmente, considerei utilizar HTML, CSS e JavaScript, mas posteriormente decidi concentrar o desenvolvimento em Python, utilizando as bibliotecas Pandas, Streamlit e Plotly. 

Prompt utilizado no Claude: " Acho melhor criar o Dashboard em python, acho que vai ficar mais dentro da proposta. " 

Durante essa etapa, continuei utilizando o ChatGPT para esclarecer dúvidas e revisar as funcionalidades, enquanto o Claude auxiliava diretamente na criação e atualização do código. 

Também comecei a documentar as decisões técnicas e a evolução do projeto por meio do PRD elaborado com o Claude. 

**Desenvolvimento da identidade visual e visualização dos dados — 17/11/2026 a 24/11/2026** 

Durante o desenvolvimento do dashboard, busquei criar uma interface que fosse visualmente agradável, organizada e de fácil compreensão, unindo design e análise de dados. 

Inicialmente optei por uma paleta em tons de vinho, bege e branco. Durante o desenvolvimento, encontrei outras referências visuais e decidi modificar a aparência do dashboard, decidi utilizar um tema escuro, com tons de vinho e marrom, degradês avermelhados, cartões arredondados e elementos em coral, buscando transmitir elegância e remeter ao setor hoteleiro. 

Prompt utilizado no Claude: "Gostaria que o dashboard seguisse o estilo das imagens de referência, mantendo a identidade visual do projeto. Utilize um fundo escuro, degradês, cartões arredondados e uma organização que facilite a leitura das informações. Além disso, explique como as alterações serão realizadas no código. " 

Para a apresentação das informações, explorei diferentes tipos de gráficos, como gráficos de barras, linhas, dispersão, histogramas, mapas de calor e gráfico Sankey. Cada visualização foi escolhida de acordo com o tipo de informação que precisava ser analisada. 

Também decidi apresentar as avaliações dos hóspedes por meio de estrelas e comentários em formato de balões, aproximando a interface de uma plataforma de avaliações. 

Prompt utilizado no Claude: "Algo que eu acho interessante ter é uma análise das avaliações dos hóspedes, utilizando as 12.077 avaliações disponíveis no conjunto de dados. Inclua notas, estrelas, comentários, sentimentos e critérios de qualidade. Utilize gráficos e filtros que permitam comparar os hotéis e identificar seus principais elogios e reclamações. " 

 

Além disso, foram acrescentados rankings, tabelas comparativas, filtros interativos, explicações dos indicadores e caixas chamadas “Em resumo”, com o objetivo de tornar os resultados mais acessíveis para pessoas que não possuem conhecimentos técnicos. 

Conseguindo unir a identidade visual do projeto à apresentação dos dados, desenvolvendo um dashboard que busca ser não apenas visualmente agradável, mas também funcional, intuitivo e informativo. 

**Revisão e aprimoramentos - 17/11/2026 a 24/11/2026**

Ao executar e analisar as primeiras versões do dashboard, identifiquei alguns problemas relacionados à interface. Os textos apresentavam pouco contraste com o fundo escuro, dificultando a leitura das informações. Além disso, alguns títulos e legendas ficavam sobrepostos aos gráficos, e o filtro de período não funcionava da maneira esperada. 

Para facilitar a identificação desses problemas, enviei capturas de tela ao Claude, explicando o que precisava ser corrigido. 

Prompts utilizados no Claude: "Percebi que no Dashboard alguns textos estão ilegíveis por conta do fundo, na foto acima está um print para você visualizar. Corrija as cores dos elementos, mantendo a identidade visual escolhida e garantindo que todas as informações sejam legíveis." 

Prompts utilizados no Claude:  "Os títulos e as legendas estão sobrepostos aos gráficos, dificultando a visualização dos dados. Ajuste os espaçamentos e a organização desses elementos, sem alterar as informações apresentadas." 

Um dos erros cometidos pela inteligência artificial foi aplicar o tema escuro sem garantir que todos os elementos da interface apresentassem contraste adequado. 

Para solucionar esses problemas, foram realizadas alterações no CSS, nas configurações dos gráficos e no formato do filtro de período, que passou a utilizar uma barra deslizante. 

Durante essa etapa, compreendi a importância de executar e testar o código gerado pela IA, pois, mesmo quando a programação funciona, podem existir problemas visuais e de usabilidade que precisam ser corrigidos. 

**Conferência dos requisitos do trabalho — 24/11 a 28/11/2026** 

Após desenvolver as principais funcionalidades do dashboard, comecei a verificar se o projeto correspondia aos requisitos solicitados no enunciado do trabalho. 

Para isso, enviei capturas de tela do dashboard ao ChatGPT, solicitando uma avaliação da interface, das funcionalidades e das informações apresentadas. 

Prompt utilizado no ChatGPT: “Analise o dashboard que desenvolvi, considerando as imagens enviadas e o enunciado do trabalho. Identifique quais requisitos já foram atendidos, quais funcionalidades ainda precisam ser desenvolvidas e quais melhorias poderiam ser realizadas.” 

A partir dessa revisão, identifiquei novas possibilidades de aprimoramento, como a comparação direta entre hotéis, recomendações estratégicas, exportação de tabelas e a criação de uma seção dedicada aos eventos e às projeções para 2029. 

**Banco de dados — 24/11 a 28/11/2026** 

Durante essa etapa, comecei a desenvolver o banco de dados utilizando SQLite e SQL, organizando as informações dos hotéis em tabelas relacionadas. Também foram desenvolvidas consultas SQL e um diagrama entidade-relacionamento.

Com o auxílio do Claude, realizei uma revisão técnica do projeto, identificando possíveis melhorias relacionadas à integridade dos dados, à normalização das tabelas, às traduções dos cenários de avaliações e aos cálculos da projeção.

Posteriormente, com o auxílio do ChatGPT, realizei a integração do banco de dados SQLite com o dashboard. Dessa forma, o painel deixou de consultar diretamente os arquivos JSONL e passou a utilizar as informações armazenadas no banco de dados.

Durante os testes, encontrei dificuldades no carregamento dos dados. Após executar novamente o código de criação do banco e reiniciar o Streamlit, consegui solucionar o problema.

Essa etapa permitiu compreender melhor a relação entre Python, SQL, banco de dados e visualização de dados, reunindo os conhecimentos adquiridos durante o curso em um único projeto.

**Ferramentas utilizadas**

Python: linguagem principal do projeto. 

Pandas: leitura, organização, relacionamento e análise dos dados. 

Streamlit: criação do dashboard interativo. 

Plotly Express: desenvolvimento dos gráficos interativos. 

Plotly Graph Objects: criação de gráficos personalizados, como o Sankey. 

WordCloud: geração de nuvens de palavras, quando disponível. 

HTML: estrutura dos cabeçalhos, cartões de avaliações, caixas de resumo e rodapé. 

CSS: personalização das cores, degradês, fontes, bordas e organização visual. 

JavaScript e Chart.js: utilizados no protótipo inicial do site. 

VS Code: ambiente de desenvolvimento e execução do código. 

Claude: criação, atualização e correção do código. 

ChatGPT: planejamento, pesquisa, esclarecimento de dúvidas e revisão do projeto. 

Kaggle: fonte do conjunto de dados. 

 

**Documentação e atualização dos PRDs — 28/11 a 29/11/2026**

Durante o desenvolvimento, utilizei documentos de requisitos do produto, chamados PRDs, para registrar os objetivos, as funcionalidades, as decisões e as alterações realizadas no projeto. 

O PRD elaborado com o ChatGPT foi utilizado para organizar o planejamento, os requisitos do trabalho e as sugestões de melhorias. Já o PRD elaborado com o Claude registrou as decisões técnicas, o desenvolvimento do código, as dificuldades encontradas e a evolução das diferentes versões do dashboard. 

Prompt utilizado no ChatGPT: “Crie o PRD completo de tudo o que conversamos.” 

Prompt utilizado no Claude: “Crie o PRD de no final de todas as nossas conversas” 

Também compartilhei o PRD elaborado pelo ChatGPT com o Claude, permitindo que as informações discutidas anteriormente fossem consideradas durante o desenvolvimento e a revisão do código. 

Esses documentos facilitaram a continuidade do projeto, evitando a perda de informações importantes e permitindo acompanhar as funcionalidades desenvolvidas e as atividades que ainda precisavam ser realizadas. 

Documentos complementares: 

PRD elaborado com o ChatGPT. 

PRD elaborado com o Claude. 

 

**Dificuldades encontradas e decisões tomadas**

Durante o desenvolvimento, encontrei dificuldades na instalação das bibliotecas Python e na execução do dashboard pelo VS Code. Com o auxílio da inteligência artificial, consegui compreender os comandos necessários e utilizar o Streamlit para visualizar o projeto no navegador. 

Também surgiram problemas relacionados à aparência do dashboard. Em algumas versões, os textos ficavam ilegíveis devido à falta de contraste entre o fundo e as letras. Os gráficos apresentavam sobreposição de títulos e legendas, e alguns campos de seleção não acompanhavam a identidade visual escolhida. 

Para solucionar esses problemas, foram realizadas alterações no CSS, nos espaçamentos dos gráficos e nas cores dos elementos. 

Durante o desenvolvimento, decidi dividir as informações em diferentes seções, utilizar filtros interativos e acrescentar explicações dos resultados, tornando o dashboard mais acessível para pessoas que não possuem conhecimentos sobre ciência de dados. 

Outra dificuldade foi compreender os indicadores específicos do setor hoteleiro. Por isso, decidi acrescentar um glossário, explicações nos cartões e caixas chamadas “Em resumo”, facilitando a interpretação dos resultados. 

Os três prompts mais úteis durante o desenvolvimento 

Prompt 1 — Planejamento do projeto (ChatGPT) 

“Estou desenvolvendo um dashboard para analisar o desempenho de 14 hotéis fictícios da cidade de Port Alder. Com base no vídeo de referência, gostaria de entender como utilizar Python, Pandas, Streamlit e Plotly Express para desenvolver meu projeto.” 

Esse prompt auxiliou na definição das ferramentas e na compreensão das etapas necessárias para desenvolver o dashboard. 

Prompt 2 — Desenvolvimento do código (Claude) 

“Preciso da sua ajuda para começar a desenvolver um dashboard. Já organizei as informações, os objetivos e os requisitos do projeto, mas ainda tenho dúvidas sobre como iniciar a programação. Gostaria que você me orientasse durante o desenvolvimento, explicando cada etapa, o funcionamento do código e o motivo das escolhas realizadas.” 

Esse prompt foi importante porque minha intenção não era apenas receber um código pronto, mas também compreender seu funcionamento e acompanhar o desenvolvimento. 

Prompt 3 — Revisão e validação (ChatGPT) 

“Analise o dashboard que desenvolvi, considerando as imagens enviadas e o enunciado do trabalho. Identifique quais requisitos já foram atendidos, quais funcionalidades ainda precisam ser desenvolvidas e quais melhorias poderiam ser realizadas.” 

Esse prompt permitiu identificar problemas, reconhecer funcionalidades que ainda precisavam ser desenvolvidas e verificar se o projeto correspondia à proposta do trabalho. 

**Erros identificados na inteligência artificial**

Durante a revisão do código desenvolvido com inteligência artificial, foram identificadas algumas inconsistências. 

Uma delas foi a utilização do símbolo R$ para representar valores que originalmente estavam em dólares americanos. Na versão atualizada, o símbolo foi alterado para US$, sem modificar os valores originais. 

Outro erro foi a utilização do título “Receita total” para um indicador que calculava apenas a receita das diárias. O nome foi corrigido para “Receita de hospedagem”, deixando a informação mais precisa. 

Também foi identificado um problema nas cores do gráfico de resultados das decisões de preços. Resultados dentro do esperado apareciam em vermelho, o que poderia causar interpretações incorretas. As cores foram reorganizadas: verde para resultados melhores, bege para resultados dentro do esperado e vermelho para resultados piores. 

Essas situações demonstraram a importância de revisar o código e não aceitar automaticamente todas as informações produzidas pela inteligência artificial. 

**Aprendizados e conclusão**

Durante o desenvolvimento do projeto, pude aplicar conhecimentos de programação, estatística, análise e visualização de dados. 

Aprendi a utilizar novas bibliotecas, desenvolver uma interface interativa, organizar informações e representar dados de diferentes maneiras. Também compreendi como o design influencia a interpretação das informações e como diferentes tipos de gráficos podem facilitar a identificação de padrões. 

O desenvolvimento me permitiu unir três áreas de interesse: programação, ciência de dados e design. 

Além disso, aprendi a utilizar a inteligência artificial de maneira mais crítica e consciente, elaborando instruções, fornecendo referências, solicitando explicações, verificando respostas, identificando erros e propondo melhorias. 

Compreendi que desenvolver um dashboard não consiste apenas em criar um código que funcione ou uma interface visualmente agradável, mas também em garantir que as informações sejam corretas, compreensíveis e úteis. 

Em um próximo projeto, pretendo organizar melhor as etapas de desenvolvimento, registrar os prompts e as dificuldades desde o início e realizar testes ao longo de todo o processo, evitando o acúmulo de correções na etapa final. 

**Documentos complementares:**

- [PRD elaborado com o ChatGPT](PRD_ChatGPT.md)
- [PRD elaborado com o Claude](PRD_Claude.md)
