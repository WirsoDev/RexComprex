# Metricas, Testes e Benchmarks

## Objetivo deste guia

Um compressor sem avaliacao rigorosa e apenas uma curiosidade. Este guia serve para transformar o teu projeto num laboratorio tecnico serio.

## O que deves medir sempre

Independentemente do metodo, regista:

- tamanho original
- tamanho comprimido
- taxa de compressao
- bits por pixel, quando fizer sentido
- tempo de compressao
- tempo de descompressao

## Formula simples de taxa de compressao

Podes pensar de varias formas.

### Razao de compressao

tamanho original / tamanho comprimido

Quanto maior, melhor a compressao.

### Percentagem de reducao

quanto espaco foi poupado em percentagem

## Corretude em compressores sem perdas

Aqui a regra e absoluta:

- a imagem reconstruida tem de ser exatamente igual

Boas verificacoes:

- comparar dimensoes
- comparar canais
- comparar cada pixel
- se quiseres, comparar ficheiro reconstruido com uma serializacao deterministica

## Qualidade em compressores com perdas

Aqui precisas de metricas e observacao visual.

### MSE

Mean Squared Error mede o erro quadratico medio por pixel.

Intuicao:

- penaliza mais erros grandes
- valor menor e melhor

### PSNR

Peak Signal-to-Noise Ratio e derivado do MSE.

Intuicao pratica:

- valor maior costuma indicar melhor qualidade

### SSIM

Structural Similarity tenta medir semelhanca estrutural de forma mais proxima da percecao humana.

E uma metrica interessante para fases mais avancadas.

## Porque metricas nao chegam sozinhas

Duas imagens podem ter metricas parecidas e parecer muito diferentes ao olho humano. Por isso:

- usa metricas
- mas olha sempre para as imagens

## Banco de testes recomendado

Mantem um conjunto fixo de imagens e usa-o em todas as fases. Isso permite comparacoes justas ao longo do projeto.

Sugestao de banco:

- uniforme preta
- uniforme branca
- gradiente
- checkerboard
- padroes repetidos
- texto sobre fundo liso
- desenho vetorial rasterizado
- fotografia natural
- retrato
- paisagem
- ruido

## O que registar por experiencia

Para cada execucao ou experiencia, guarda:

- metodo
- parametros
- imagem usada
- tamanho final
- tempo
- metricas de qualidade, se houver perdas
- observacoes visuais

## Como fazer comparacoes honestas

Quando comparares dois metodos, tenta controlar:

- mesma imagem
- mesmo formato de entrada
- mesma maquina
- mesmo criterio de medicao

Se mudares muitas coisas ao mesmo tempo, a comparacao fica fraca.

## Perguntas de benchmark que valem ouro

1. O metodo comprime melhor imagens suaves ou detalhadas?
2. O ganho compensa o tempo extra?
3. O metodo escala bem com imagens maiores?
4. A descompressao e simples ou cara?
5. A qualidade visual cai de forma aceitavel?

## Tabelas e relatorios

Vale muito a pena criares tabelas comparativas no teu diario tecnico. Mesmo que sejam simples, ajudam muito a consolidar aprendizagem.

Campos recomendados:

- metodo
- imagem
- taxa de compressao
- tempo de compressao
- tempo de descompressao
- MSE
- PSNR
- notas visuais

## Casos limite que nao podes ignorar

- largura impar
- altura impar
- imagens muito pequenas
- imagens muito grandes
- blocos incompletos
- imagens com valores extremos
- dados sem compressibilidade aparente

## O que significa um benchmark "bom"

Um benchmark e bom quando:

- e repetivel
- usa varias imagens
- regista contexto suficiente
- permite comparacoes justas
- ajuda a tomar decisoes de design

## Critero de sucesso desta fase

Esta fase esta concluida quando:

- ja nao avalias compressores "a olho" apenas
- tens um conjunto fixo de imagens de teste
- consegues justificar conclusoes com numeros e observacoes visuais
- comparas metodos com disciplina
