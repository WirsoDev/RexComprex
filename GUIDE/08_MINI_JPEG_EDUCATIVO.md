# Mini-JPEG Educativo

## Objetivo deste guia

Este guia junta varias ideias anteriores num compressor inspirado em JPEG. Nao vais tentar replicar o standard real na totalidade. O objetivo e construir uma versao educativa, clara e implementavel por uma pessoa so.

## Filosofia certa para esta fase

Nao tentes ser fiel ao formato JPEG real em todos os detalhes. O foco deve ser:

- compreender o pipeline
- implementar as etapas nucleares
- medir o efeito de cada etapa

## Pipeline conceptual recomendado

Segue este fluxo geral:

1. Ler imagem RGB.
2. Converter para YCbCr.
3. Aplicar opcionalmente chroma subsampling.
4. Dividir em blocos.
5. Aplicar DCT a cada bloco.
6. Quantizar coeficientes.
7. Reordenar em zig-zag.
8. Aplicar RLE aos zeros.
9. Aplicar Huffman ou outro codificador estatistico.
10. Guardar formato proprio.
11. Reconstruir no caminho inverso.

## Etapa 1: Conversao para YCbCr

Esta etapa separa brilho e cor.

Objetivo:

- tratar luminancia com mais cuidado
- permitir compressao mais agressiva nas componentes cromaticas

## Etapa 2: Chroma subsampling

Podes comecar sem esta etapa. Quando o pipeline principal estiver estavel, acrescentas.

Boa estrategia pedagogica:

1. Primeiro 4:4:4 sem subsampling.
2. Depois 4:2:2.
3. Por fim 4:2:0.

Assim percebes claramente o impacto visual e estrutural de cada mudanca.

## Etapa 3: Blocos

Usa blocos pequenos e consistentes. O tamanho classico e 8 x 8 porque:

- e tradicional
- e didatico
- permite comparar intuitivamente resultados

Precisas de decidir como lidar com bordas:

- padding
- crop controlado
- blocos incompletos com regra propria

## Etapa 4: DCT

A DCT converte pixels do bloco em coeficientes de frequencia.

O que deves observar:

- DC muito importante
- muitos AC pequenos
- blocos suaves geram coeficientes mais concentrados

## Etapa 5: Quantizacao

Esta e a etapa onde realmente aparece a compressao com perdas forte.

Em vez de uma unica intensidade de quantizacao, usa uma tabela conceptual:

- pouca agressividade em baixas frequencias
- mais agressividade em altas frequencias

Isto faz sentido porque:

- baixas frequencias afetam muito a aparencia geral
- altas frequencias afetam detalhe fino e ruido

## Etapa 6: Zig-zag

Depois da quantizacao, muitos coeficientes de alta frequencia tornam-se zero.

A leitura em zig-zag tenta ordenar os coeficientes de forma a:

- colocar primeiro os mais relevantes
- empurrar muitos zeros para o fim

Isto prepara muito bem o terreno para RLE.

## Etapa 7: RLE de zeros

Aqui o RLE reaparece num contexto muito melhor do que nas imagens cruas.

Porque agora:

- ha sequencias longas de zeros
- essas sequencias sao muito comuns
- o custo do RLE tende a compensar bastante mais

## Etapa 8: Huffman

Depois de RLE e quantizacao, a distribuicao dos simbolos costuma ser favoravel para codificacao estatistica.

Huffman aqui faz muito mais sentido do que diretamente sobre pixels crus.

## Etapa 9: Descompressao

O caminho inverso deve ser tratado com o mesmo rigor:

1. descodificar simbolos
2. desfazer RLE
3. reconstruir ordem do zig-zag
4. desquantizar
5. aplicar transformacao inversa
6. recompor blocos
7. reconstituir canais
8. converter de volta para RGB

## Ordem de construcao recomendada

Nao implementes tudo de uma vez. Segue esta progressao:

1. DCT e inversa em blocos, sem quantizacao.
2. Validar reconstrucao quase perfeita ou erro numerico esperado.
3. Acrescentar quantizacao controlada.
4. Visualizar efeito na imagem.
5. Acrescentar zig-zag.
6. Acrescentar RLE.
7. Acrescentar Huffman.
8. Acrescentar subsampling de cor.

## O que tens de documentar em cada etapa

- tamanho antes e depois
- imagem reconstruida
- artefactos visiveis
- impacto de diferentes niveis de quantizacao
- comportamento em diferentes tipos de imagem

## Erros comuns nesta fase

### Querer optimizar demasiado cedo

Primeiro faz o pipeline ficar correto e observavel. So depois pensas em eficiencia.

### Misturar demasiadas mudancas ao mesmo tempo

Se mudares DCT, quantizacao e subsampling de uma vez, nao percebes qual etapa causou o efeito observado.

### Nao testar com imagens diferentes

Fotos, texto, graficos e imagens sinteticas comportam-se de formas muito diferentes.

## Como saber se o teu mini-JPEG esta pedagogicamente bom

Esta fase esta forte quando:

- consegues explicar cada etapa de memoria
- consegues dizer onde a perda acontece
- consegues justificar porque certos coeficientes se tornam zero
- percebes porque RLE e Huffman agora funcionam melhor
- observas claramente a relacao entre qualidade e taxa de compressao
