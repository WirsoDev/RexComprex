# Fundamentos de Imagem

## Objetivo deste guia

Antes de comprimir imagens, tens de perceber claramente o que e uma imagem do ponto de vista computacional. Este guia prepara-te para isso.

## O que e uma imagem digital

Uma imagem digital e uma grelha discreta de amostras. Cada posicao da grelha corresponde a um pixel. Cada pixel guarda um ou mais valores numericos.

Os casos mais comuns sao:

- grayscale: um valor por pixel
- RGB: tres valores por pixel
- RGBA: quatro valores por pixel

Cada valor costuma estar num intervalo fixo, por exemplo:

- 0 a 255 em 8 bits
- 0 a 65535 em 16 bits
- 0.0 a 1.0 em formatos normalizados ou de processamento interno

## Resolucao

Resolucao e o numero de pixels na largura e na altura.

Exemplo conceptual:

- largura = numero de colunas
- altura = numero de linhas

O numero total de pixels e:

largura x altura

Se a imagem tiver RGB, o numero total de amostras escalares e:

largura x altura x 3

## Canais

Os canais representam componentes separadas da imagem.

### Grayscale

Um unico canal representa intensidade luminosa.

### RGB

Tres canais:

- vermelho
- verde
- azul

Cada pixel combina os tres canais para formar uma cor.

### YCbCr

Mais tarde vais usar este espaco de cor para compressao com perdas.

- Y: luminancia
- Cb: diferenca azul
- Cr: diferenca vermelha

Este espaco de cor e importante porque separa brilho de cor, algo muito util para compressao perceptual.

## Profundidade de cor

Bit depth diz quantos bits guardam cada amostra.

Se usas 8 bits por canal:

- cada canal tem 256 niveis possiveis

Se usas RGB com 8 bits por canal:

- cada pixel tem 24 bits

## Representacao matricial

Uma imagem grayscale pode ser vista como uma matriz 2D.

Uma imagem RGB pode ser vista como:

- uma matriz 2D de tripletos
- ou tres matrizes 2D separadas

E muito util saber alternar entre estas duas formas mentais.

## Ordem de armazenamento

Quando uma imagem e guardada em memoria ou num ficheiro, os dados seguem alguma ordem. Precisas de a definir claramente.

As mais comuns sao:

- linha a linha
- coluna a coluna
- canal intercalado
- canal separado

Exemplo conceptual de RGB intercalado:

R G B R G B R G B ...

Exemplo conceptual de canais separados:

todos os R, depois todos os G, depois todos os B

## O que deves dominar antes de comprimir

Tens de ser capaz de responder com confianca a estas perguntas:

1. Como reconstruir a posicao de um pixel a partir de uma sequencia linear?
2. Como separar canais?
3. Como voltar a juntar canais?
4. Como representar uma imagem pequena na tua cabeca ou em papel?
5. Como confirmar se duas imagens sao exatamente iguais?

## Formatos simples para aprendizagem

Comeca por formatos muito faceis de entender.

### PGM

Bom para grayscale. Simples e otimo para testes iniciais.

### PPM

Bom para RGB. Mantem a estrutura simples.

Com estes formatos consegues focar-te na compressao sem seres soterrado por detalhes de formatos complexos.

## Imagens de teste pedagogicas

Cria ou arranja imagens pequenas e controladas. Elas vao ensinar-te muito.

### Imagem uniforme

Todos os pixels iguais.

Boa para:

- RLE
- verificar descompressao
- medir overhead

### Gradiente

Valores mudam suavemente.

Boa para:

- predicao
- transformacoes
- estudar distribuicoes de erros

### Checkerboard

Alternancia forte entre dois valores.

Boa para:

- mostrar limites de certos compressores
- testar blocos
- estudar altas frequencias

### Ruido aleatorio

Quase sem padrao.

Boa para:

- mostrar quando compressao falha
- perceber limites teoricos

### Fotografia natural

Boa para:

- avaliar cenarios reais
- observar correlacao espacial
- estudar compressao com perdas

## Conceito de correlacao espacial

Pixels vizinhos, em imagens naturais, tendem a ser parecidos. Isto e fundamental para compressao de imagem.

Se o pixel atual for parecido com o da esquerda, ou com o de cima, entao:

- ha redundancia local
- podes prever o valor
- ou podes transformar os dados para uma forma mais compacta

## Frequencia espacial

Este conceito vai tornar-se essencial nas fases avancadas.

### Baixa frequencia

Mudancas suaves e lentas na imagem.

### Alta frequencia

Mudancas bruscas, detalhes finos, bordas, ruido.

A compressao com perdas costuma preservar melhor baixas frequencias e degradar mais altas frequencias.

## Checklist de preparacao

Antes de passares ao primeiro compressor, garante que consegues:

1. Ler uma imagem simples e extrair dimensoes.
2. Obter os valores dos pixels numa estrutura coerente.
3. Reconstruir a imagem sem alteracoes.
4. Trabalhar com grayscale e depois RGB.
5. Criar um pequeno conjunto de testes com imagens artificiais.

## Sinais de que ja dominas esta fase

Ja podes avançar quando:

- consegues explicar uma imagem como uma matriz de valores
- percebes a diferenca entre pixels, canais e ficheiro
- sabes porque `PGM` e `PPM` sao bons formatos de estudo
- consegues imaginar como uma imagem pode ser percorrida linha a linha ou por blocos
