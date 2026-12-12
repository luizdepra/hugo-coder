+++
authors = ["Programador Solitário"]
title = "Mais Conteúdo Rico"
date = "2023-07-11"
description = "Uma breve descrição sobre Shortcodes customizados do Hugo Coder"
tags = [
    "hugo",
    "markdown",
    "css",
    "html",
    "shortcodes",
]
categories = [
    "sintaxe",
    "demonstração do tema",
]
series = ["Demonstração do Tema"]
+++

O Hugo Coder proporciona alguns Shortcodes Customizados.

## <!--more-->

## Shortcodes Avisos

{{< notice note >}}
Uma nota aqui.
{{< /notice >}}

{{< notice tip >}}
Estou lhe dando uma dica.
{{< /notice >}}

{{< notice example >}}
Isso é um exemplo.
{{< /notice >}}

{{< notice question >}}
Isso é um pergunta?
{{< /notice >}}

{{< notice info >}}
Note que essa caixa contém informações.
{{< /notice >}}

{{< notice warning >}}
Este é o último aviso!
{{< /notice >}}

{{< notice error >}}
Há um erro no seu código.
{{< /notice >}}

## Shortcode Tooltip

Passe o mouse ou foque em {{< tooltip "tooltip inline" "Um balão de texto em HTML e CSS puro, sem JavaScript." >}} para ver a nota flutuante.

Você também pode posicioná-lo {{< tooltip text="abaixo do texto" tip="Use `position=\"bottom\"` para abrir para baixo." position="bottom" >}} ou incluir {{< tooltip "Markdown rico" "Suporta **negrito**, *itálico* e `código inline`." >}}.
