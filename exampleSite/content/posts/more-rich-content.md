+++
authors = ["Lone Coder"]
title = "More Rich Content"
date = "2023-07-11"
description = "A brief description about Hugo Coder's Custom Shortcodes"
tags = [
    "hugo",
    "markdown",
    "css",
    "html",
    "shortcodes",
]
categories = [
    "theme demo",
    "syntax",
]
series = ["Theme Demo"]
+++

Hugo Coder provides some Custom Shortcodes.

## <!--more-->

## Shortcodes Avisos

{{< notice note >}}
One note here.
{{< /notice >}}

{{< notice tip >}}
I'm giving a tip about something.
{{< /notice >}}

{{< notice example >}}
This is an example.
{{< /notice >}}

{{< notice question >}}
Is this a question?
{{< /notice >}}

{{< notice info >}}
Notice that this box contain information.
{{< /notice >}}

{{< notice warning >}}
This is the last warning!
{{< /notice >}}

{{< notice error >}}
There is an error in your code.
{{< /notice >}}

## Figure Alignment

{{< figure src="/images/N90.jpg" alt="N90" caption="Right-aligned figure" class="right" >}}

Figures can be aligned to the right or left of surrounding text using `class="right"` or `class="left"` on Hugo's built-in `figure` shortcode. On desktop viewports the image floats cleanly beside the paragraph with proper spacing, while on smaller screens (`<= 768px`) it automatically stacks full-width above the text.

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

{{< figure src="/images/N90.jpg" alt="N90" caption="Left-aligned figure" class="left" >}}

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum. Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium.
