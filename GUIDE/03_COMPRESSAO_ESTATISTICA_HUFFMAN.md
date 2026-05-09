# Compressao Estatistica e Huffman

## Objetivo deste guia

Depois de explorares repeticao direta com RLE, o passo seguinte e perceber como a frequencia dos simbolos pode ser usada para codificar dados de forma mais eficiente.

## Ideia central

Se alguns simbolos aparecem muito mais do que outros, nao faz sentido dar a todos o mesmo custo em bits. Os simbolos frequentes devem receber codigos curtos. Os simbolos raros podem receber codigos maiores.

Essa e a intuicao da compressao estatistica.

## Conceito de simbolo

Um simbolo nao tem de ser obrigatoriamente um pixel bruto. Pode ser:

- um valor grayscale
- um pixel RGB
- um erro de predicao
- um comprimento de run
- um coeficiente quantizado

Esta flexibilidade e muito importante. Muitas vezes a compressao fica forte nao por mudares o codificador, mas porque escolheste simbolos mais compressiveis.

## Frequencia e probabilidade

Se um simbolo aparece `n` vezes num total de `N`, a probabilidade empirica desse simbolo e:

p = n / N

A distribuicao de probabilidades da-te uma fotografia estatistica dos dados.

## Entropia de Shannon

A entropia mede o numero medio minimo de bits por simbolo que um codificador ideal precisaria, assumindo aquele modelo de probabilidades.

Formula:

H = - soma de p(x) log2 p(x)

Intuicao:

- se todos os simbolos forem igualmente provaveis, a entropia e alta
- se alguns simbolos dominarem, a entropia baixa

Entropia baixa significa maior potencial de compressao estatistica.

## Huffman

Huffman construi uma arvore de codigos prefix-free com base nas frequencias dos simbolos.

### Ideia intuitiva

- simbolos frequentes ficam perto da raiz
- simbolos raros ficam mais fundo
- caminhos mais curtos correspondem a menos bits

### Porque e prefix-free importante

Nenhum codigo pode ser prefixo de outro. Isso garante que a descodificacao e inequivoca.

## O que deves implementar mentalmente primeiro

Antes de pensar na estrutura concreta, assegura que entendes o pipeline:

1. Percorres os dados e contas frequencias.
2. Constrois um modelo de simbolos.
3. Geras codigos curtos e longos.
4. Transformas a sequencia original numa sequencia binaria compacta.
5. Guardas informacao suficiente para o descodificador reconstruir o mesmo modelo.

## O problema escondido

O descodificador precisa de saber o codigo de cada simbolo. Logo, tens de guardar a arvore, ou alguma representacao equivalente.

Isto introduz overhead.

Se os dados forem pequenos, o custo de guardar o modelo pode anular a compressao.

## Onde Huffman pode ser usado no teu projeto

Nao penses em Huffman como um compressor isolado apenas para pixels crus. Ele aparece muito bem como segunda fase.

Exemplos:

- Huffman sobre pixels grayscale
- Huffman sobre valores depois de RLE
- Huffman sobre erros de predicao
- Huffman sobre coeficientes quantizados

Muitas vezes o melhor sitio para Huffman e depois de algum passo que reorganize a distribuicao dos dados.

## O que esperar em imagens cruas

Se aplicares Huffman diretamente a pixels de uma fotografia:

- pode haver algum ganho
- mas normalmente nao sera espetacular

Se aplicares Huffman a erros de predicao ou a dados transformados:

- a distribuicao pode ficar muito mais concentrada
- o ganho costuma ser melhor

## Experiencias obrigatorias

### Experiencia 1: imagem uniforme

Espera entropia muito baixa.

### Experiencia 2: gradiente

A distribuicao pode nao ser tao concentrada nos pixels crus, mas pode melhorar depois de predicao.

### Experiencia 3: ruido

Entropia alta, pouco potencial de compressao.

### Experiencia 4: fotografia natural

Resultado intermédio. Melhor quando combinas com outras tecnicas.

## Conceitos matematicos que deves consolidar

### Media de bits por simbolo

Compara:

- codificacao fixa
- codificacao Huffman

### Eficiencia relativa

Compara o custo medio real com a entropia teorica.

Se estiver muito acima, o teu modelo ou representacao pode estar longe do ideal.

## Porque esta fase e tao importante

Huffman ensina-te que compressao nao e apenas "encontrar repeticoes visiveis". Tambem pode ser:

- modelar probabilidades
- reorganizar simbolos
- aproveitar distribuicoes enviesadas

Este e um salto conceptual grande.

## Perguntas para fechar esta fase

1. Qual e a entropia dos teus dados de entrada?
2. Qual e a entropia depois de um pre-processamento?
3. Quanto overhead custa guardar o modelo?
4. Huffman faz sentido diretamente sobre pixels crus?
5. Em que representacao os teus dados ficam mais compressiveis?

## Extensoes teoricas

Vale a pena estudares, mesmo sem implementar ja:

- arithmetic coding
- codificacao adaptativa
- modelos contextuais

Nao precisas disso agora, mas ajuda-te a ver que Huffman e apenas uma etapa da historia.

## Critero de sucesso desta fase

Esta fase esta concluida quando:

- percebes bem frequencias, probabilidades e entropia
- consegues explicar porque codigos curtos devem ir para simbolos frequentes
- sabes que o modelo tambem custa espaco
- comparaste Huffman sozinho com Huffman combinado com outras tecnicas
