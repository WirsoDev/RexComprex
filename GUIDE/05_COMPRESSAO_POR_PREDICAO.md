# Compressao por Predicao

## Objetivo deste guia

A predicao e uma das ideias mais elegantes da compressao de imagem. Em vez de guardares diretamente o valor de cada pixel, tentas prever esse valor com base no contexto local. Depois guardas apenas o erro da previsao.

## Ideia central

Se uma imagem tem correlacao espacial, o pixel atual costuma ser parecido com os seus vizinhos. Logo:

valor real = previsao + erro

Se a previsao for boa, o erro tende a ser pequeno. E erros pequenos, com distribuicao concentrada em torno de zero, costumam ser mais faceis de comprimir.

## Porque isto funciona em imagens

Em fotografias e em muitas imagens naturais:

- zonas suaves mudam lentamente
- pixels adjacentes sao parecidos
- existe continuidade espacial

Por isso, prever com base no pixel da esquerda, de cima ou de ambos costuma funcionar muito melhor do que usar os valores crus.

## Preditores simples que deves estudar

### Vizinho da esquerda

Previsao baseada no pixel imediatamente anterior da mesma linha.

### Vizinho de cima

Previsao baseada no pixel da linha anterior na mesma coluna.

### Media de vizinhos

Previsao baseada na media simples entre esquerda e cima.

### Preditores mais ricos

Mais tarde podes estudar combinacoes com diagonal e regras condicionais, mas nao precisas de comecar por ai.

## O que realmente comprimes

Nao comprimes diretamente a imagem. Comprimes a imagem residual:

erro = valor real - previsao

Esta imagem de erros costuma ter:

- muitos valores pequenos
- forte concentracao em zero
- distribuicao estatistica melhor para Huffman

## Ponto tecnico importante: valores negativos

Os erros de previsao podem ser:

- negativos
- zero
- positivos

Tens de pensar como vais representar isso no teu formato. Esta parte e muito educativa, porque te obriga a sair do conforto dos pixels de 0 a 255 e a pensar em dominio numerico.

## Porque esta fase e tao importante

Aqui começas a aprender uma ideia profunda:

nao precisas de comprimir os dados originais se conseguires encontrar uma representacao equivalente mais compressivel.

Isto e um principio geral que reaparece em toda a compressao moderna.

## Fluxo conceptual

O pipeline desta fase deve ficar claro na tua cabeca:

1. Leres os pixels.
2. Para cada pixel, calculares uma previsao com base em vizinhos ja conhecidos.
3. Calculares o erro.
4. Guardares os erros.
5. Opcionalmente aplicares um codificador estatistico aos erros.
6. Na descompressao, reconstruíres pixel a pixel usando a mesma previsao e os erros guardados.

## Porque o descodificador tem de seguir a mesma ordem

Na reconstrucao, cada novo pixel depende dos anteriores ja reconstruidos. Isto ensina-te a importancia de pipelines deterministas e reversiveis.

## Experiencias obrigatorias

### Experiencia 1: gradiente suave

Espera erros pequenos e compressao boa.

### Experiencia 2: fotografia natural

Espera melhoria em relacao a pixels crus.

### Experiencia 3: checkerboard

Pode produzir erros alternantes e menos favoraveis.

### Experiencia 4: ruido

Previsao quase inutil, erros continuam grandes.

## Como comparar preditores

Para cada preditor, observa:

- distribuicao dos erros
- percentagem de erros zero
- amplitude tipica dos erros
- entropia dos erros
- taxa final de compressao

## Ligacao com formatos reais

A compressao por predicao aparece em muitos sistemas reais, especialmente em formatos sem perdas e em codecs que exploram correlacao local.

## Questao de RGB

Quando passares para RGB, tens varias opcoes:

- prever cada canal independentemente
- explorar correlacao entre canais

Para um primeiro projeto, prever cada canal separadamente costuma ser uma boa escolha pedagogica.

## O que esta fase te ensina

- uso de contexto local
- reversibilidade
- vantagem de trabalhar em residuais
- combinacao entre predicao e codificacao estatistica

## Perguntas para fechar esta fase

1. Qual e o melhor preditor para os teus testes?
2. Em que tipo de imagem a predicao traz maior ganho?
3. Como mudou a entropia dos dados depois da predicao?
4. Faz sentido combinar predicao com RLE?
5. O custo extra do preditor compensa?

## Critero de sucesso desta fase

Esta fase esta concluida quando:

- consegues reconstruir exatamente a imagem original
- percebes porque os erros sao mais compressiveis do que os pixels crus
- comparaste varios preditores simples
- mediste o ganho da combinacao predicao + Huffman
