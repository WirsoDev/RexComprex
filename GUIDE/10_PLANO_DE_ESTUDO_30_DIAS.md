# Plano de Estudo de 30 Dias

## Objetivo deste plano

Este plano foi desenhado para te manter em movimento sem te esmagar. A ideia e avançares todos os dias um pouco, sempre com foco em aprendizagem, experimentacao e consolidacao.

Nao precisas de seguir ao minuto. Usa-o como estrutura. Se um dia render mais, excelente. Se render menos, ajustas. O importante e manter o fio condutor.

## Semana 1: Fundamentos e preparacao

### Dia 1

Le `00_GUIA_GERAL.md` e `01_FUNDAMENTOS_DE_IMAGEM.md`.

Objetivo do dia:

- perceber a arquitetura geral do projeto
- clarificar o que e compressao sem perdas e com perdas
- decidir que formatos simples vais usar primeiro

### Dia 2

Define a representacao interna da tua imagem.

Objetivo do dia:

- decidir como vais pensar grayscale e RGB
- decidir a ordem dos dados
- escrever notas sobre as tuas decisoes

### Dia 3

Trabalha no parsing de um formato simples e na reconstrucao sem alteracoes.

Objetivo do dia:

- conseguir ler e reconstruir imagens simples

### Dia 4

Cria o teu conjunto inicial de imagens de teste.

Objetivo do dia:

- ter imagens uniformes
- gradientes
- checkerboard
- ruido
- uma fotografia

### Dia 5

Prepara um formato proprio simples para guardares metadados e dados transformados.

Objetivo do dia:

- pensar como o teu compressor vai serializar informacao

### Dia 6

Revisao tecnica da semana.

Perguntas:

- percebo bem a minha representacao?
- consigo fazer ida e volta sem perdas?
- tenho casos de teste suficientes?

### Dia 7

Escreve um mini-relatorio da semana.

Regista:

- decisoes tomadas
- dificuldades
- duvidas
- proximos passos

## Semana 2: Primeiros compressores sem perdas

### Dia 8

Le `02_COMPRESSAO_RLE.md`.

Objetivo do dia:

- perceber profundamente onde RLE funciona e onde falha

### Dia 9

Desenha o teu RLE para grayscale.

Objetivo do dia:

- definir como representas runs
- decidir se trabalhas linha a linha ou globalmente

### Dia 10

Valida RLE em imagens artificiais.

Objetivo do dia:

- confirmar corretude
- observar overhead

### Dia 11

Estende ou planeia RLE para RGB.

Objetivo do dia:

- comparar estrategias por pixel e por canal

### Dia 12

Le `03_COMPRESSAO_ESTATISTICA_HUFFMAN.md`.

Objetivo do dia:

- consolidar entropia, frequencia e simbolos

### Dia 13

Analisa distribuicoes dos teus dados.

Objetivo do dia:

- perceber se os simbolos escolhidos sao bons para codificacao estatistica

### Dia 14

Escreve uma comparacao entre RLE e codificacao estatistica a nivel conceptual.

## Semana 3: Modelos mais fortes

### Dia 15

Le `04_COMPRESSAO_POR_DICIONARIO_LZ.md`.

Objetivo do dia:

- perceber a familia LZ e decidir se queres implementa-la ja ou mais tarde

### Dia 16

Le `05_COMPRESSAO_POR_PREDICAO.md`.

Objetivo do dia:

- perceber porque residuais costumam ser melhores que pixels crus

### Dia 17

Desenha e compara varios preditores simples.

Objetivo do dia:

- escolher um conjunto pequeno de preditores para testar

### Dia 18

Analisa os erros de predicao nas imagens de teste.

Objetivo do dia:

- observar concentracao em zero
- pensar na combinacao com Huffman

### Dia 19

Compara todos os metodos sem perdas estudados ate agora.

Objetivo do dia:

- identificar os mais promissores

### Dia 20

Le `09_METRICAS_TESTES_E_BENCHMARKS.md`.

Objetivo do dia:

- melhorar o rigor experimental

### Dia 21

Escreve relatorio intermédio.

Inclui:

- o melhor metodo ate agora
- o mais facil
- o mais educativo
- o mais dececionante e porquê

## Semana 4: Compressao com perdas e mini-JPEG

### Dia 22

Le `06_COMPRESSAO_POR_BLOCOS_E_TRANSFORMACAO.md`.

Objetivo do dia:

- perceber blocos, frequencias e DCT a nivel intuitivo

### Dia 23

Le `07_COMPRESSAO_COM_PERDAS.md`.

Objetivo do dia:

- consolidar YCbCr, subsampling e quantizacao

### Dia 24

Le `08_MINI_JPEG_EDUCATIVO.md`.

Objetivo do dia:

- entender o pipeline completo do mini-JPEG

### Dia 25

Desenha o pipeline completo em papel ou num documento.

Objetivo do dia:

- clarificar ordem de etapas
- definir o que vai ser opcional na primeira versao

### Dia 26

Implementa ou planeia a parte de blocos e transformacao.

Objetivo do dia:

- validar a logica estrutural antes de entrares em quantizacao

### Dia 27

Acrescenta quantizacao e estuda o impacto visual.

Objetivo do dia:

- perceber visualmente o custo da compressao

### Dia 28

Acrescenta zig-zag, RLE de zeros e codificacao estatistica.

Objetivo do dia:

- fechar o pipeline principal do mini-JPEG

### Dia 29

Faz benchmarks comparativos entre:

- compressores sem perdas
- compressor com perdas
- variantes com parametros diferentes

### Dia 30

Fecha o ciclo com um relatorio final.

Responde:

1. O que aprendeste sobre compressao?
2. Que tecnicas foram mais eficazes?
3. Que tecnicas foram mais divertidas?
4. O que farias numa versao 2?
5. Onde sentes que cresceste como programador?

## Como usar este plano sem stress

Se falhares um dia, nao tens de recomecar. Basta retomar. O objetivo nao e disciplina perfeita. E continuidade.

## Resultado esperado ao fim dos 30 dias

Se seguires este plano com honestidade, no fim deves ter:

- uma compreensao solida de varias familias de compressao
- um projeto Python educativo interessante
- mais seguranca com desenho de software e experimentacao
- material muito bom para portefolio e conversa tecnica
