# Compressao com Perdas

## Objetivo deste guia

Agora entras no territorio em que a reconstrucao nao precisa de ser perfeita. O foco passa a ser:

- reduzir muito o tamanho
- controlar o erro
- preservar qualidade visual aceitavel

## Mudanca de mentalidade

Na compressao sem perdas, a pergunta central e:

"consigo reconstruir exatamente os dados?"

Na compressao com perdas, a pergunta passa a ser:

"consigo remover informacao menos importante sem degradar demasiado a percecao visual?"

## Tipos de redundancia agora relevantes

### Redundancia estatistica

Continua a existir e continua a ser util.

### Redundancia estrutural

Tambem continua a existir, sobretudo com transformacoes.

### Redundancia perceptual

Esta torna-se crucial. O sistema visual humano nao percebe tudo com a mesma sensibilidade.

## Sensibilidade do sistema visual humano

De forma simplificada:

- somos mais sensiveis a luminancia do que a crominancia
- somos mais sensiveis a estruturas largas do que a detalhe muito fino
- pequenas alteracoes em altas frequencias podem ser menos visiveis

Esta observacao justifica muitas tecnicas de compressao com perdas.

## RGB nao e o melhor espaco para comprimir perceptualmente

Para compressao com perdas, e muito comum converter RGB para YCbCr.

### Porque isso ajuda

Porque separa:

- brilho
- cor

Como o olho e mais exigente com o brilho, podes tratar estas componentes de forma diferente.

## Chroma subsampling

Esta tecnica reduz a resolucao das componentes de cor.

Formatos conceptuais comuns:

- 4:4:4
- 4:2:2
- 4:2:0

### Intuicao

Guardas cor com menos detalhe espacial do que brilho.

### Vantagem

Reduzes bastante dados com perda visual moderada em muitos casos.

### Risco

Pode degradar bordas coloridas ou texto.

## Quantizacao

Quantizacao e o coracao da compressao com perdas.

Depois de uma transformacao, reduzes a precisao dos coeficientes.

Intuitivamente:

- divides
- arredondas
- perdes detalhe fino

Se quantizares pouco:

- melhor qualidade
- menor compressao

Se quantizares muito:

- pior qualidade
- maior compressao

## O trade-off fundamental

Toda a compressao com perdas vive no equilibrio entre:

- tamanho
- qualidade
- complexidade

Nao existe "melhor" universal. Existe apenas a melhor configuracao para um objetivo concreto.

## Artefactos comuns

Quando começas a remover informacao, surgem defeitos visiveis. E importante saber identificá-los.

### Blocking

Blocos tornam-se visiveis, sobretudo com quantizacao forte.

### Ringing

Aparecem ondulacoes ou halos perto de bordas.

### Blurring

Perda de nitidez e detalhe fino.

### Color bleeding

A cor "escorre" ou perde definicao, sobretudo com subsampling agressivo.

## Como estudar esta fase com disciplina

Para cada escolha de compressao com perdas, regista:

- que etapa introduziu a perda
- quanto reduziu o tamanho
- que artefactos surgiram
- se a degradacao e aceitavel para aquele tipo de imagem

## Tipos de imagem que deves testar

### Fotografia natural

Boa para avaliar compressao perceptual classica.

### Texto sobre fundo liso

Boa para mostrar falhas visuais rapidamente.

### Graficos e interfaces

Boas para mostrar que nem toda a imagem tolera o mesmo tipo de perda.

### Imagens coloridas com bordas fortes

Boas para testar subsampling de crominancia.

## O que precisas de perceber profundamente

1. Onde a perda entra no pipeline.
2. Como a perda se propaga na reconstrucao.
3. Que tipo de detalhe e mais sacrificado.
4. Porque a avaliacao visual continua importante mesmo com metricas.

## Perguntas para fechar esta fase

1. Porque RGB nao e o espaco mais conveniente para esta fase?
2. O que a quantizacao faz realmente?
3. Porque a perda em altas frequencias pode ser menos visivel?
4. Que artefactos observaste?
5. Em que imagens o teu compressor com perdas resulta pior?

## Critero de sucesso desta fase

Esta fase esta concluida quando:

- percebes claramente o papel de YCbCr
- entendes chroma subsampling a nivel conceptual
- sabes explicar quantizacao como controlo de precisao
- consegues relacionar parametros de compressao com artefactos visuais
