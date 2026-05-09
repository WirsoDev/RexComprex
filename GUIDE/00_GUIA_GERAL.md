# Guia Geral

## Objetivo do projeto

Queres criar um compressor de imagens em Python para aprender e manter o habito de programar. A melhor forma de fazer isso e construir uma sequencia de compressores, do mais simples ao mais complexo, percebendo em cada etapa:

- o que esta a ser comprimido
- que redundancia esta a ser explorada
- como e feita a descompressao
- que ganhos reais existem
- que custos aparecem

Este projeto e excelente porque junta programacao, matematica, desenho de software e pensamento experimental.

## O que significa "comprimir uma imagem"

Comprimir uma imagem significa encontrar uma forma mais eficiente de representar a mesma informacao, ou uma aproximacao visualmente aceitavel dela, usando menos bits.

Existem duas grandes familias:

- compressao sem perdas
- compressao com perdas

### Compressao sem perdas

Na descompressao, a imagem reconstruida tem de ser exatamente igual ao original, pixel por pixel.

Esta familia e ideal para:

- aprender fundamentos
- validar pipelines
- praticar serializacao e parsing
- desenvolver rigor tecnico

### Compressao com perdas

Na descompressao, a imagem reconstruida nao precisa de ser identica ao original. Aceita-se alguma perda de informacao se o resultado visual continuar bom.

Esta familia e ideal para:

- estudar percecao visual
- aprender transformacoes matematicas
- perceber trade-offs reais da engenharia

## Ordem recomendada de construcao

Segue esta ordem. Ela foi pensada para minimizar confusao e maximizar aprendizagem.

1. Representar imagens simples internamente.
2. Ler e escrever formatos simples.
3. Construir um formato teu de ficheiro.
4. Fazer um compressor muito simples sem perdas.
5. Medir os resultados em varias imagens.
6. Introduzir compressores estatisticos.
7. Introduzir predicao.
8. Experimentar trabalho por blocos.
9. Estudar compressao com perdas.
10. Construir um mini-JPEG educativo.
11. Criar um sistema de comparacao e benchmarks.

## Estrutura mental do sistema

Mesmo sem escrever codigo aqui, convem teres um modelo mental claro do pipeline. Quase todos os teus compressores vao encaixar nesta ideia:

1. Ler a imagem.
2. Converter para uma representacao interna.
3. Aplicar um ou mais passos de transformacao.
4. Codificar os dados resultantes.
5. Guardar num formato com metadados suficientes.
6. No caminho inverso, descodificar e reconstruir.

As palavras importantes aqui sao:

- representacao
- transformacao
- codificacao
- serializacao
- reconstrucao

## Primeiras decisoes que deves tomar

Antes de implementares qualquer compressor, define algumas regras do teu projeto.

### Formato de entrada inicial

Comeca com formatos muito simples:

- `PGM` para grayscale
- `PPM` para RGB

Estes formatos sao muito mais faceis para estudar do que PNG ou JPEG.

### Tipo de imagem inicial

Comeca por grayscale, porque:

- tens apenas um canal
- a analise e mais simples
- fica mais facil perceber se a compressao esta a funcionar

Depois estendes para RGB.

### Unidade de trabalho

Decide como pensas a imagem:

- por pixel
- por linha
- por canal
- por bloco

No inicio, usar linhas ou pixels costuma ser mais simples. Mais tarde, blocos tornam-se muito importantes.

## O que deves medir desde o inicio

Nao esperes pelas fases avancadas para fazer analise. Desde o primeiro compressor, mede:

- tamanho original
- tamanho comprimido
- taxa de compressao
- tempo de compressao
- tempo de descompressao
- corretude da reconstrucao

Na compressao com perdas, acrescenta:

- MSE
- PSNR
- SSIM, se decidires ir mais longe
- avaliacao visual

## Tipos de imagens que deves usar nos testes

Usa sempre um conjunto variado. Se testares apenas com uma fotografia, vais tirar conclusoes fracas.

Cria uma pequena colecao com:

- imagem toda preta
- imagem toda branca
- gradiente horizontal
- gradiente vertical
- checkerboard
- formas geometricas
- linhas finas
- ruido aleatorio
- fotografia natural
- imagem com texto

Cada uma destas imagens revela coisas diferentes sobre o compressor.

## O que e "redundancia"

Compressao funciona porque os dados reais costumam ter padroes. Existem varios tipos de redundancia.

### Redundancia por repeticao

Se o mesmo valor aparece muitas vezes seguidas, podes representar isso de forma mais compacta. E a ideia do RLE.

### Redundancia estatistica

Se certos simbolos aparecem muito mais que outros, podes dar codigos mais curtos aos mais frequentes. E a ideia do Huffman.

### Redundancia estrutural

Se o valor atual pode ser previsto a partir dos vizinhos, em vez de guardares o valor guardas o erro de previsao. E a ideia da predicao.

### Redundancia perceptual

Se ha partes da informacao a que o olho humano e menos sensivel, podes aproximar essas partes e reduzir dados. E a base da compressao com perdas.

## Como pensar como engenheiro durante o projeto

Em cada nova tecnica, responde por escrito a estas perguntas:

1. O que esta realmente a ser comprimido?
2. Que padrao ou redundancia esta a ser explorado?
3. Porque e que este metodo deve funcionar neste tipo de dados?
4. Em que casos deve falhar?
5. Qual e o custo computacional?
6. Qual e o custo de complexidade da implementacao?
7. Como valido que esta correto?

Se souberes responder a estas perguntas, estas mesmo a aprender.

## Erros comuns que deves evitar

### Querer logo fazer algo industrial

Nao tentes começar por suportar formatos reais complexos. Isso desvia-te da aprendizagem principal.

### Nao separar compressao de parsing

O leitor de imagem e o compressor devem ser problemas diferentes. Se misturares tudo, vais ter mais dificuldade em testar.

### Nao ter casos de teste artificiais

As imagens artificiais sao excelentes para perceber o comportamento do algoritmo. Nao uses apenas fotos.

### Nao comparar com baseline

O teu compressor novo tem de ser comparado com algo simples. Caso contrario, nao sabes se estas realmente a melhorar.

### Nao aceitar resultados maus

Alguns metodos vao piorar o tamanho em certos casos. Isso faz parte. Tambem e aprendizagem.

## Caminho completo do projeto

O percurso ideal fica assim:

1. Fundamentos de imagem.
2. Formatos simples.
3. RLE.
4. Huffman e entropia.
5. Dicionarios LZ.
6. Predicao.
7. Blocos e transformacoes.
8. Compressao com perdas.
9. Mini-JPEG educativo.
10. Metricas e benchmarks.

No fim, o teu projeto deve permitir comparar varias abordagens de forma objetiva.

## Critero de sucesso real

O projeto esta a correr bem se, ao longo das etapas, tu passares de:

- "sei usar Python"

para:

- "sei modelar dados"
- "sei desenhar pipelines reversiveis"
- "sei medir qualidade e eficiencia"
- "sei justificar tecnicamente trade-offs"
- "sei explicar por que motivo um compressor funciona ou falha"

Esse e o verdadeiro salto de junior para mid.
