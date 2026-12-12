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

## Alinhamento de Figuras

{{< figure src="/images/N90.jpg" alt="N90" caption="Figura alinhada à direita" class="right" >}}

Figuras podem ser alinhadas à direita ou à esquerda do texto usando `class="right"` ou `class="left"` no shortcode nativo `figure` do Hugo. Em telas maiores a imagem flutua ao lado do parágrafo com espaçamento adequado, e em telas menores (`<= 768px`) ela se ajusta automaticamente ocupando toda a largura acima do texto.

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

{{< figure src="/images/N90.jpg" alt="N90" caption="Figura alinhada à esquerda" class="left" >}}

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum. Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium.
