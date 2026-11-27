# Caso Zero

Protótipo que fiz para o Desafio de Inovação do estágio da YouShop (2027).

A ideia é pegar um relato vago, tipo "minha comissão não caiu", e chegar num passo a passo que o QA consiga reproduzir.

## Como rodar

Precisa do Python 3.7 ou mais novo. Não precisa instalar nada.

```bash
python caso_zero.py
```

## Como funciona

O código cria 5.000 jornadas aleatórias (clique, venda e reembolso) e compara o resultado do motor de comissão com o que deveria acontecer. Quando dá diferença, ele vai tirando eventos para deixar o caso menor, sem perder o erro.

Coloquei dois bugs de propósito no motor:

- na janela de 7 dias, a venda feita no 7º dia fica de fora;
- no reembolso parcial, a comissão não é descontada.

## O que ainda falta

Por enquanto só funcionam a simulação e a redução do caso. Ainda quero fazer:

- a IA ler o ticket e sugerir as jornadas (hoje elas são aleatórias);
- gerar o teste automatizado para o QA.

Outra limitação: o nome de cada falha só funciona para esses dois bugs. O código apenas olha se o caso tem reembolso ou não.
