# Compressao por Dicionario: LZ

## Objetivo deste guia

Esta fase introduz uma familia muito importante de compressores: os metodos baseados em dicionario, como LZ77, LZ78 e LZW. Mesmo que acabes por nao usar estes metodos como centro do teu compressor de imagens, estudá-los vai aprofundar bastante a tua intuicao sobre repeticao, referencias e desenho de formatos.

## Ideia central

Em vez de guardar sempre os dados literalmente, podes guardar referencias a sequencias que ja apareceram.

Ou seja, quando surge um padrao repetido:

- em vez de repetir os simbolos
- apontas para uma ocorrencia anterior

Esta e a base conceptual dos metodos Lempel-Ziv.

## Diferenca para RLE

RLE comprime repeticao consecutiva muito simples.

LZ tenta comprimir repeticao mais geral:

- sequencias maiores
- padroes que reaparecem mais tarde
- estruturas repetidas nao necessariamente uniformes

## LZ77: intuicao

LZ77 olha para uma janela recente do que ja foi visto e procura a melhor correspondencia com o que vem a seguir.

Quando encontra uma boa correspondencia, em vez de guardar os simbolos novamente, guarda algo conceptual como:

- distancia para tras
- comprimento da correspondencia
- eventual simbolo seguinte

## LZ78: intuicao

LZ78 construi um dicionario de frases vistas ao longo do processamento. Em vez de procurar numa janela deslizante, vai atribuindo indices a padroes.

## LZW: intuicao

LZW e uma evolucao classica da ideia de dicionario, famosa por aparecer historicamente em varios sistemas.

## Porque isto e interessante em imagens

Imagens tambem podem ter padroes repetidos:

- texturas
- bordas repetidas
- simbolos iguais
- blocos semelhantes
- regiões copiada visualmente

Contudo, em fotografias naturais, estas repeticoes nem sempre aparecem como sequencias lineares simples. Por isso, LZ nem sempre e tao natural para imagem crua quanto para texto.

## Onde esta a aprendizagem forte aqui

Mesmo que a compressao final nao seja incrivel, estudar LZ ajuda-te a aprender:

- busca de padroes
- trade-off entre tempo e compressao
- janelas e contextos
- custo de referencias
- desenho de tokens heterogeneos

## Decisoes importantes

### Como linearizar a imagem

Se trabalhares a imagem como uma unica sequencia linear, a ordem de percurso influencia fortemente o que pode ser reaproveitado.

Vale a pena comparar:

- percurso linha a linha
- canais separados
- blocos serializados

### Tamanho da janela

Em LZ77, uma janela maior:

- pode encontrar matches melhores
- aumenta custo de pesquisa

### Comprimento minimo para referencia compensar

Se a referencia ocupar mais espaco do que os dados literais, nao compensa.

Isto ensina-te um principio central da compressao:

- nem toda a estrutura repetida merece ser codificada como repeticao

## Casos onde LZ pode ser interessante

- imagens sinteticas
- tiles
- sprites
- icon sets
- imagens com padroes repetidos
- canais ou blocos com repeticoes estruturais

## Casos onde LZ pode ser fraco

- fotografias sem padroes lineares fortes
- ruido
- imagens em que a linearizacao destrua a localidade estrutural

## Experiencias recomendadas

### Experiencia 1: imagem com padrao repetido horizontalmente

Boa para testar matches lineares.

### Experiencia 2: imagem com blocos repetidos

Boa para perceber limites da serializacao por linhas.

### Experiencia 3: fotografia natural

Boa para comparar com RLE e Huffman.

### Experiencia 4: sprite sheet

Boa para ver se referencias locais ajudam.

## Ligacao a formatos reais

Muitos formatos reais usam familias relacionadas com LZ em contextos diferentes. Estudar isto vai ajudar-te a perceber melhor compressores usados em ficheiros gerais e alguns formatos de imagem sem perdas.

## O que observar nos resultados

Nao olhes apenas para a taxa de compressao. Observa tambem:

- tempo de pesquisa
- impacto do tamanho da janela
- impacto da ordem de leitura
- complexidade do descodificador

## Perguntas para fechar esta fase

1. Que tipo de repeticoes a tua representacao linear torna visiveis?
2. LZ faz mais sentido antes ou depois de outro pre-processamento?
3. Qual e o custo real de guardar referencias?
4. Em que imagens LZ supera RLE?
5. Em que imagens LZ nao compensa a complexidade?

## Critero de sucesso desta fase

Esta fase esta concluida quando:

- percebes bem a diferenca entre repeticao consecutiva e repeticao referenciada
- sabes explicar LZ77, LZ78 e LZW a alto nivel
- fizeste testes em imagens com e sem padroes repetidos
- percebeste que a forma de linearizar a imagem altera o poder do metodo
