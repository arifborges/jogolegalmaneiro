# Documentação do Projeto Pong (Refatorado)

## Visão Geral

O projeto foi refatorado utilizando Programação Orientada a Objetos, com foco em abstração, separação de responsabilidades e melhoria da legibilidade. O código foi dividido em arquivos específicos para organizar melhor cada parte do sistema.

---

## Estrutura do Código

### config.py

Arquivo responsável por armazenar constantes do sistema, como dimensões da tela, cores, velocidades e configurações gerais. Isso evita repetição de valores e facilita alterações futuras.

### audio.py

Responsável por toda a parte de áudio do jogo. Centraliza sons de colisão, pontuação, vitória e a música de fundo. Isso reduz o acoplamento com o restante do código.

### bola.py

Contém a classe Bola, responsável por representar e controlar o comportamento das bolas no jogo. Inclui movimentação, colisões e renderização.

### raquete.py

Define a classe Raquete, responsável pela movimentação dos jogadores e desenho na tela.

### jogo.py

Classe principal que controla a lógica do jogo. Gerencia estado (menu, jogando, vitória), pontuação, colisões, spawn de bolas e integração entre os objetos.

### main.py

Ponto de entrada do sistema. Inicializa o pygame e executa o loop principal do jogo.

---

## Aplicação dos Conceitos

### Abstração

As entidades principais (Bola, Raquete e Jogo) foram separadas em classes, cada uma com responsabilidades bem definidas.

### Separação de Responsabilidades

Cada arquivo e classe possui uma função específica, evitando que uma parte do código faça mais do que deveria.

### SOLID

* S (Single Responsibility): cada classe tem uma única responsabilidade.
* O (Open/Closed): o código permite extensão (ex: novas mecânicas de bola) sem modificar a base.
* D (Dependency Inversion): o sistema de áudio foi separado da lógica principal.

### Legibilidade

Foram utilizados nomes claros, organização em funções e divisão por arquivos para facilitar leitura e manutenção.

### Documentação

O código foi estruturado de forma clara e com organização lógica, facilitando entendimento geral do sistema.

---

## Task 1: Feedback Sonoro e Áudio Imersivo

Foi implementado um sistema de áudio com diferentes tipos de feedback:

* Som de colisão com raquetes e paredes (som de bambu, escolhido porque bambu é uma planta legal).
* Som de pontuação para indicar quando um jogador marca ponto.
* Música de fundo em loop durante o jogo (restart), escolhida por ser calma e retumbante.
* Som de vitória ao final da partida é do Ayrton Senna, incluído porque ele é incrível.

Esses elementos aumentam a imersão e dão retorno imediato ao jogador sobre suas ações.

---

## Task 2: Dinâmica de Movimentação Aleatória

Foi adicionada variação aleatória na trajetória da bola após colisões.

* Ao colidir com paredes ou raquetes, a velocidade vertical ou horizontal recebe uma pequena variação aleatória.
* Isso impede que o movimento seja previsível e totalmente linear.
* Exige maior tempo de reação e atenção do jogador.

Essa mudança melhora a dinâmica e dificuldade do jogo.

---

## Task 3: Mecânica de Multiplicação e Distração

Foi implementado um sistema de múltiplas bolas com base em tempo e colisão:

* A cada 5 segundos, se houver colisão com a raquete, a bola se divide em 4.
* Apenas uma bola é a "verdadeira", responsável por pontuar.
* As demais são falsas e servem como distração.
* Cada bola falsa recebe uma cor aleatória para dificultar a identificação.

Essa mecânica aumenta a complexidade e torna o jogo mais desafiador.

---

## Observação

Durante o desenvolvimento, não realizei os merges no GitHub após cada tarefa, como solicitado no fluxo de trabalho. As funcionalidades foram implementadas, porém o histórico de versionamento não seguiu exatamente o padrão exigido.
