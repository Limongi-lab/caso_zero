# Caso Zero

Protótipo do Desafio de Inovação, Programa de Estágio YouShop 2027.

**Ideia:** transformar um relato vago ("minha comissão não caiu") em um caso reproduzível para o QA.

## Como rodar

Precisa apenas de Python 3.7 ou superior, sem bibliotecas externas.

```bash
python caso_zero.py
```

## O que o protótipo faz

1. Gera 5.000 jornadas aleatórias de cliques, vendas e reembolsos (semente fixa, resultado repetível).
2. Compara um motor de comissão com a especificação.
3. Quando os dois divergem, remove eventos até chegar a uma jornada em que não dá para tirar mais nenhum sem a falha sumir.
4. Imprime os passos, o resultado esperado e o obtido.

O motor tem dois bugs plantados:

- **Borda da janela de atribuição:** usa `< 7` dias, mas a especificação aceita `<= 7`.
- **Reembolso parcial:** só estorna comissão quando o reembolso cobre o valor da venda; a especificação estorna proporcionalmente ao valor reembolsado.

## Proposta completa e o que ainda não está implementado

| Etapa | Situação |
| --- | --- |
| IA lê o ticket e propõe hipóteses de jornada | Próximo passo |
| Jornadas geradas a partir dessas hipóteses | Próximo passo (hoje são aleatórias) |
| Simulação e comparação com a especificação | Implementado |
| Redução da jornada | Implementado |
| Relatório com passos, esperado e obtido | Implementado (saída no terminal) |
| Geração de teste automatizado para o QA | Próximo passo |

## Limitações

- A função `causa()` só distingue os dois bugs plantados: se a jornada reduzida tem reembolso, o rótulo é "reembolso parcial"; se não tem, é "borda da janela de atribuição". Um bug diferente receberia um rótulo errado.
- O programa guarda um exemplo por rótulo.
- A especificação foi escrita no próprio protótipo. Em um uso real, ela precisaria ser revisada pelo time de produto.
