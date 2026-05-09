# Compressao por Blocos e Transformacao

## Objetivo deste guia

Esta fase serve para preparar a entrada na compressao com perdas moderna. O salto principal aqui e deixar de olhar para a imagem apenas como uma sequencia de pixels e passar a tratá-la como um conjunto de blocos com estrutura local.

## Porque trabalhar por blocos

Dividir a imagem em blocos pequenos traz varias vantagens:

- localidade
- simplicidade de processamento
- possibilidade de transformacoes matematicas
- controlo mais fino da compressao

Blocos classicos:

- 8 x 8
- 16 x 16

## O que muda ao trabalhar por blocos

Quando deixas de processar a imagem inteira e passas para blocos, certas propriedades tornam-se mais visiveis:

- energia local
- textura local
- detalhe local
- frequencias dominantes em cada regiao

## Custo e risco dos blocos

Blocos tambem trazem problemas:

- overhead de segmentacao
- necessidade de lidar com margens
- possiveis artefactos de bloco
- perda de contexto global

## O que e uma transformacao

Uma transformacao pega nos dados num certo dominio e converte-os para outro dominio mais util para analise ou compressao.

No caso de imagem:

- dominio espacial: valores dos pixels
- dominio transformado: coeficientes que representam componentes estruturais, como frequencias

## Intuicao sobre frequencias em imagem

Pensa num bloco 8 x 8.

Se os valores mudam devagar:

- ha predominio de baixa frequencia

Se ha padroes alternados, bordas intensas ou detalhe fino:

- ha mais alta frequencia

## Porque isto ajuda a comprimir

Em muitas imagens naturais, a maior parte da informacao perceptualmente importante concentra-se em componentes de baixa frequencia. Se conseguires separar essas componentes das menos importantes, podes comprimir melhor.

## DCT: o conceito essencial

A DCT, ou Discrete Cosine Transform, e a transformacao mais importante para o teu percurso.

Nao precisas de mergulhar logo na derivacao formal. Primeiro entende a intuicao:

- cada bloco passa a ser descrito por uma combinacao de padroes base
- o coeficiente principal mede a componente media
- os outros coeficientes medem variacoes de frequencia crescente

## Leitura intuitiva dos coeficientes

Num bloco transformado:

- canto superior esquerdo: muito baixa frequencia
- mais para a direita e para baixo: frequencias mais altas

Esta organizacao vai ser muito importante mais tarde para quantizacao e zig-zag.

## Porque esta fase vem antes da compressao com perdas

Compressao com perdas eficaz nao e apenas "atirar fora bits". E reorganizar a imagem de forma a saber onde a perda doi menos.

Transformacoes como a DCT fazem exatamente isso:

- redistribuem a informacao
- concentram energia
- tornam a perda mais controlavel

## O que deves estudar com atencao

### Energia do bloco

Percebe que alguns blocos sao suaves e outros sao ricos em detalhe. Isso reflete-se nos coeficientes.

### Coeficiente DC e coeficientes AC

O coeficiente DC representa grosso modo o nivel medio do bloco.

Os coeficientes AC representam variacoes em torno dessa media.

### Concentração de energia

Em imagens naturais, muitos coeficientes de alta frequencia tendem a ser pequenos.

Isto cria uma oportunidade excelente para compressao.

## Experiencias recomendadas

### Bloco uniforme

Espera quase toda a energia concentrada no coeficiente DC.

### Gradiente suave

Espera energia em baixas frequencias.

### Checkerboard

Espera energia relevante em altas frequencias.

### Ruido

Energia mais espalhada.

## O que deves observar

Nao precisas de olhar apenas para a imagem final. Observa tambem:

- distribuicao dos coeficientes
- quantos coeficientes ficam perto de zero
- diferenca entre blocos suaves e texturados

## Ligacao ao que vem a seguir

Esta fase prepara diretamente:

- quantizacao
- zig-zag
- RLE de zeros
- codificacao entropica de coeficientes

## Perguntas para fechar esta fase

1. Porque e util trocar o dominio espacial pelo dominio de frequencia?
2. O que distingue o coeficiente DC dos AC?
3. Em que tipos de blocos a energia se concentra mais?
4. Porque e que muitos coeficientes pequenos sao uma boa noticia para compressao?

## Critero de sucesso desta fase

Esta fase esta concluida quando:

- percebes bem a diferenca entre pixel e coeficiente transformado
- sabes explicar o conceito de baixa e alta frequencia
- percebes porque blocos e transformacoes abrem a porta para compressao com perdas mais inteligente
