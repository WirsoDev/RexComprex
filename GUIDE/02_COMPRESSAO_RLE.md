# Compressao RLE

## Objetivo deste guia

RLE, ou Run-Length Encoding, e o melhor primeiro compressor para este projeto. Nao porque seja poderoso, mas porque e simples, visual e altamente educativo.

## Ideia central

Se um valor aparece repetido muitas vezes seguidas, em vez de guardares cada ocorrencia individualmente, guardas:

- o valor
- o numero de repeticoes

Ou seja, em vez de guardar:

valor, valor, valor, valor, valor

guardas algo conceptualmente equivalente a:

valor x quantidade

## Porque isto comprime

Este metodo explora repeticao consecutiva. Se a imagem tiver longas sequencias de pixels iguais, o numero de simbolos a guardar diminui bastante.

## Quando funciona bem

RLE funciona muito bem em imagens com:

- grandes areas planas
- poucos detalhes
- iconografia simples
- mascaras
- imagens binarias
- desenhos com poucos tons

## Quando funciona mal

RLE funciona mal em:

- fotografias naturais
- ruido aleatorio
- imagens com detalhe fino constante
- dados onde o mesmo valor raramente se repete seguidamente

Em certos casos, o ficheiro comprimido pode ficar maior do que o original.

## Escolhas de design importantes

Mesmo um compressor simples obriga-te a decidir detalhes importantes.

### O que e uma "run"

Uma run e uma sequencia de ocorrencias consecutivas do mesmo simbolo.

Tens de decidir:

- qual e o simbolo
- onde a run termina
- como representas o comprimento

### Em grayscale

O simbolo e o valor do pixel.

### Em RGB

Podes fazer de varias formas:

- tratar cada pixel RGB completo como um simbolo
- comprimir cada canal separadamente
- linearizar a imagem e comprimir a sequencia resultante

Cada opcao muda o comportamento do algoritmo.

## Pergunta importante: linha a linha ou imagem inteira

Se percorreres a imagem inteira como uma unica sequencia, uma run pode atravessar linhas.

Se comprimires linha a linha, cada linha recomeça.

Isto tem impacto:

- pode simplificar a implementacao
- pode facilitar debug
- pode limitar o ganho

Vale a pena experimentares ambas as abordagens.

## Formato conceptual do output

Mesmo sem codigo, pensa no que tens de guardar.

No minimo:

- largura
- altura
- numero de canais
- profundidade de bits, se quiseres ser rigoroso
- lista das runs

Cada run precisa de:

- simbolo
- comprimento

## Trade-off central do RLE

Cada run precisa de metadados. Se as runs forem muito curtas, esse overhead pode anular o beneficio.

Ou seja:

- runs longas ajudam muito
- runs curtas podem prejudicar

## Como estudar RLE de forma seria

Nao basta implementares e dizeres "funciona". Usa este guiao de analise.

### Teste 1: imagem uniforme

Esperado:

- compressao muito forte

### Teste 2: bandas horizontais largas

Esperado:

- compressao boa, sobretudo se percorres linha a linha

### Teste 3: checkerboard

Esperado:

- compressao fraca ou muito fraca

### Teste 4: ruido aleatorio

Esperado:

- quase sempre mau resultado

### Teste 5: fotografia

Esperado:

- pouco ganho ou piora

## O que vais aprender com RLE

RLE ensina-te conceitos fundamentais:

- diferenca entre dados e metadados
- impacto do formato do output
- importancia do tipo de imagem
- custo do overhead
- validacao de ida e volta

## Perguntas que tens de responder no fim desta fase

1. Em que tipo de imagem RLE tem melhor desempenho?
2. Como muda o resultado entre grayscale e RGB?
3. Vale mais a pena comprimir por linha ou globalmente?
4. O teu formato de runs tem overhead excessivo?
5. Em que ponto uma run curta deixa de compensar?

## Extensoes interessantes

Quando tiveres a versao basica estavel, podes explorar:

- RLE aplicado por canal
- RLE depois de outro pre-processamento
- RLE de zeros em vez de valores arbitrarios
- comparacao entre imagens sinteticas e reais

Esta ultima ideia vai ser especialmente importante quando chegares a JPEG, porque la o RLE e muito usado sobre sequencias com muitos zeros.

## Critero de sucesso desta fase

Esta fase esta concluida quando:

- consegues comprimir e descomprimir corretamente
- percebes porque o metodo funciona
- tens exemplos concretos em que comprime bem e em que falha
- mediste a taxa de compressao em varios tipos de imagem
- consegues explicar o papel do overhead no resultado final
