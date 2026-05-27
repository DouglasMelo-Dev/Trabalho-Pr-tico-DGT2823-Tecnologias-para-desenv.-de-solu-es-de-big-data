# Trabalho Prático - DGT2823

Disciplina: Tecnologias para desenvolvimento de soluções de Big Data

## Objetivo

Este projeto demonstra, usando Python e a biblioteca Pandas, como:

- Ler um arquivo CSV;
- Criar subconjuntos de dados;
- Configurar a exibição máxima de linhas;
- Exibir as primeiras e últimas linhas de um DataFrame;
- Obter informações gerais sobre os dados;
- Realizar limpeza e transformação de dados.

## Arquivos do projeto

- `dados.csv`: conjunto de dados utilizado no trabalho.
- `trabalho_pratico.py`: script Python com as microatividades e o trabalho prático.
- `requirements.txt`: dependência necessária para executar o projeto.

## Como executar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute o script:

```bash
python trabalho_pratico.py
```

## Tratamentos realizados

No trabalho prático foram realizados os seguintes tratamentos:

1. Leitura do arquivo CSV com separador `;`;
2. Criação de uma cópia do DataFrame original;
3. Substituição dos valores nulos da coluna `Calories` por `0`;
4. Substituição inicial dos valores nulos da coluna `Date` por `1900/01/01`;
5. Substituição de `1900/01/01` por `NaN`, conforme roteiro da atividade;
6. Correção específica da data `20201226`;
7. Conversão da coluna `Date` para o tipo `datetime`;
8. Remoção dos registros com valores nulos na coluna `Date`;
9. Exibição final do DataFrame tratado.

## Resultado esperado

Ao final da execução, o DataFrame estará tratado, sem valores nulos em `Calories` e sem registros com `Date` nulo.
