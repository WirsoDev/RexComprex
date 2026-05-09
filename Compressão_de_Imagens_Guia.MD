# Compressão de Imagens — Guia Completo

# 1. O que é compressão?

Compressão consiste em representar informação usando menos dados.

Exemplo simples:

txt AAAAAAAAAA 

Pode ser representado como:

txt A x10 

A informação mantém-se, mas ocupa menos espaço.

---

# 2. Como uma imagem é representada

Uma imagem digital é uma grelha de pixels.

Cada pixel normalmente contém:
- Red (R)
- Green (G)
- Blue (B)

Cada canal normalmente usa 8 bits:

txt 0 → 255 

Logo:
- 1 pixel = 3 bytes
- imagem 1920x1080 ≈ 6MB sem compressão

---

# 3. Tipos de compressão

## Lossless

Sem perda de informação.

A imagem reconstruída é exatamente igual.

### Exemplos
- PNG
- ZIP
- FLAC

---

## Lossy

Perde alguma informação para ganhar maior compressão.

Tenta remover apenas o que o olho humano nota menos.

### Exemplos
- JPEG
- MP3
- H264

---

# 4. Roadmap recomendado

## Fase 1
Criar compressor simples lossless.

## Fase 2
Aprender compressão baseada em padrões.

## Fase 3
Implementar Huffman.

## Fase 4
Criar mini JPEG.

---

# 5. Formato de imagem simples

Antes de lidar com PNG ou JPEG, usa algo simples.

## PPM

Formato extremamente simples:
- sem compressão,
- fácil de ler,
- perfeito para aprendizagem.

Exemplo:

txt WIDTH HEIGHT R G B R G B 

---

# 6. Run Length Encoding (RLE)

O algoritmo mais simples possível.

## Ideia

Se vários pixels forem iguais:

txt RED RED RED RED RED 

Guardar:

txt RED x5 

---

## Exemplo

txt A A A A B B C C C 

Transforma-se em:

txt (A,4) (B,2) (C,3) 

---

## Quando funciona bem?

- Céu
- Fundos sólidos
- Áreas com pouca variação

---

## Quando funciona mal?

- Muito detalhe
- Ruído
- Texturas complexas

---

# 7. Estrutura de ficheiro

Podes criar o teu próprio formato:

txt MAGIC_BYTES WIDTH HEIGHT DATA 

Exemplo:

txt IMGC 1920 1080 ... 

---

# 8. Compressão baseada em padrões

Agora a compressão começa a ficar mais inteligente.

---

## Problema

RLE não ajuda muito em:

txt ABABABABAB 

---

## Solução

Guardar referências para padrões anteriores.

---

## Exemplo

txt ABCABCABCABC 

Pode tornar-se:

txt ABC [volta atrás 3 chars e copia] 

---

# 9. Algoritmos importantes

## LZ77
Base de:
- ZIP
- PNG

## LZW
Usado em:
- GIF

---

# 10. Redundância

Compressão funciona porque dados reais têm padrões.

### Imagem aleatória
→ difícil de comprimir

### Céu azul
→ muito fácil de comprimir

---

# 11. Entropia

Conceito fundamental.

Quanto mais previsível algo é:
- menos bits precisas.

Quanto mais aleatório:
- mais bits precisas.

---

# 12. Huffman Coding

Usado em:
- JPEG
- ZIP
- MP3

---

## Ideia

Valores frequentes:
- códigos pequenos

Valores raros:
- códigos maiores

---

## Exemplo

Em vez de:

txt A = 000 B = 001 C = 010 

Fazes:

txt A = 0 B = 10 C = 11 

---

# 13. Média de bits

A média de bits usada depende da probabilidade dos símbolos.

Fórmula:

txt média = Σ p(x) * bits(x) 

Onde:
- p(x) = probabilidade

---

# 14. Como funciona o JPEG

JPEG não comprime pixels diretamente.

Ele comprime:
- frequências visuais.

---

# 15. RGB → YCbCr

O JPEG converte:
- RGB

Para:
- Y = luminosidade
- Cb = azul
- Cr = vermelho

---

## Porque?

O olho humano:
- nota muito mais brilho,
- nota menos detalhe de cor.

---

# 16. Fórmula simplificada de luminosidade

txt Y = 0.299R + 0.587G + 0.114B 

---

# 17. Chroma Subsampling

Guardar menos detalhe de cor.

Exemplo:

txt 4:4:4 → sem perda 4:2:0 → menos cor 

---

# 18. Blocos 8x8

JPEG divide a imagem em pequenos blocos:
- 8x8 pixels

Cada bloco é comprimido separadamente.

---

# 19. DCT — Discrete Cosine Transform

A parte mais importante do JPEG.

---

## O que faz?

Transforma:
- pixels

Em:
- frequências

---

## Frequências baixas
Mudanças suaves.

## Frequências altas
Detalhes e ruído.

---

# 20. Quantização

Aqui acontece a verdadeira compressão.

---

## Fórmula simplificada

txt Q = C / T 

Onde:
- C = coeficiente
- T = valor da tabela

Depois arredonda-se.

---

## Exemplo

txt 3 / 20 = 0.15 → 0 

---

# 21. Porque isto funciona?

O olho humano:
- não nota bem frequências altas.

Então o JPEG remove-as.

---

# 22. Zig-Zag Scan

O JPEG reorganiza coeficientes:
- baixas frequências primeiro,
- altas frequências no fim.

Isto cria muitos zeros consecutivos.

---

# 23. Depois aplica:
- RLE
- Huffman

Ou seja:
o JPEG combina vários algoritmos.

---

# 24. Porque aparecem artefactos JPEG?

Porque:
- a imagem é processada em blocos 8x8.

Com baixa qualidade:
- os blocos tornam-se visíveis.

---

# 25. Pipeline completo do JPEG

txt RGB ↓ YCbCr ↓ Subsampling ↓ Blocos 8x8 ↓ DCT ↓ Quantização ↓ Zig-zag ↓ RLE ↓ Huffman ↓ Ficheiro final 

---

# 26. Delta Encoding

Guardar diferenças em vez de valores completos.

---

## Exemplo

txt 100 101 102 103 

Transforma-se em:

txt 100 1 1 1 

Muito mais compressível.

---

# 27. Conceitos importantes

## Bit packing
Guardar dados ao nível do bit.

## Streams
Ler dados continuamente.

## Buffers
Memória temporária.

## Endianness
Ordem dos bytes.

## Transformadas
Converter dados para outro domínio.

---

# 28. Como medir compressão

## Compression Ratio

txt tamanho original / tamanho comprimido 

---

## PSNR

Mede qualidade visual.

txt PSNR = 10 * log10(MAX² / MSE) 

Onde:
- MAX = valor máximo do pixel
- MSE = erro médio

---

# 29. Projeto recomendado

## Nível 1
- Ler/escrever PPM
- Criar RLE

---

## Nível 2
- Huffman
- Bit manipulation

---

## Nível 3
- RLE + Huffman

---

## Nível 4
Mini JPEG:
- grayscale
- blocos 8x8
- DCT
- quantização

---

# 30. Dica importante

Começa tudo em grayscale.

1 canal apenas:
- menos bugs,
- menos complexidade,
- foco total nos algoritmos.

---

# 31. Conceitos avançados para estudar depois

- Shannon Entropy
- Fourier Transform
- Wavelets
- Arithmetic Coding
- Predictive Coding

---

# 32. Mentalidade da compressão

Compressão é:

> descobrir estrutura escondida nos dados.

Quanto mais estrutura:
- melhor comprime.

Quanto mais caos:
- pior comprime.

---

# 33. Projeto final sugerido

Criar uma app que:
- mostra cada fase do pipeline,
- altera qualidade em tempo real,
- mostra artefactos,
- compara algoritmos.

Isso já é um projeto extremamente sólido de engenharia gráfica.

---