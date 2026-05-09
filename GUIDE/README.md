# Projeto: Compressor de Imagens em Python

Este conjunto de ficheiros foi pensado como um percurso de estudo completo para construíres, passo a passo, um compressor de imagens educativo em Python. O objetivo principal nao e apenas "ter um programa que comprime". O verdadeiro objetivo e perceberes porque e que certos metodos funcionam, onde falham, que matematica usam e como organizar um projeto tecnico de forma progressiva.

Este material foi escrito para te acompanhar desde o nivel mais introdutorio ate uma versao educativa de um compressor inspirado em JPEG. Nao ha codigo em lado nenhum. A ideia e que tu implementes tudo sozinho, mas com um mapa claro do que estudar, em que ordem e com que criterios validar cada fase.

## Como usar estes ficheiros

Le os guias por esta ordem:

1. `00_GUIA_GERAL.md`
2. `01_FUNDAMENTOS_DE_IMAGEM.md`
3. `02_COMPRESSAO_RLE.md`
4. `03_COMPRESSAO_ESTATISTICA_HUFFMAN.md`
5. `04_COMPRESSAO_POR_DICIONARIO_LZ.md`
6. `05_COMPRESSAO_POR_PREDICAO.md`
7. `06_COMPRESSAO_POR_BLOCOS_E_TRANSFORMACAO.md`
8. `07_COMPRESSAO_COM_PERDAS.md`
9. `08_MINI_JPEG_EDUCATIVO.md`
10. `09_METRICAS_TESTES_E_BENCHMARKS.md`
11. `10_PLANO_DE_ESTUDO_30_DIAS.md`

Podes seguir isto de duas formas:

- Como tutorial linear, implementando um modulo de cada vez.
- Como referencia, indo a cada guia quando estiveres a construir essa parte do projeto.

## Filosofia do projeto

Este projeto fica muito mais forte se o tratares como um laboratorio de aprendizagem. Em vez de apagares versoes antigas, vai guardando cada compressor como uma etapa. No fim, deves ter varias tecnicas disponiveis e conseguir comparar:

- taxa de compressao
- tempo de compressao
- tempo de descompressao
- dificuldade de implementacao
- robustez
- perda visual, quando existir

## Resultado ideal no fim

No estado final, o teu projeto pode ter algo parecido com isto a nivel conceptual:

- um leitor de imagens simples
- uma representacao interna consistente
- varios compressores independentes
- varios descompressores independentes
- uma camada de avaliacao
- um conjunto de imagens de teste
- um relatorio tecnico das tuas conclusoes

## Regra mais importante

Trabalha primeiro com formatos simples e dados controlados. Nao comeces por PNG ou JPEG real. Comeca por imagens cruas, grayscale, RGB simples, e ficheiros faceis de parsear. O objetivo inicial e entender compressao, nao lutar contra a complexidade de formatos industriais.

## O que vais aprender

Se levares este projeto ate ao fim, vais praticar:

- estruturas de dados
- manipulacao binaria
- desenho de formatos de ficheiro
- teoria da informacao
- estatistica basica
- processamento de imagem
- algebra linear basica
- avaliacao experimental
- organizacao de projeto

## Nota importante

Sempre que um guia falar em "implementar", interpreta isso como:

- desenhar a logica
- definir a estrutura
- escrever a tua propria versao
- testar
- medir
- comparar

Sem copiar codigo de lado nenhum. O valor deste projeto esta exatamente em tu pensares em cada detalhe.
