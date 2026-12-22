````{bronvermelding}
Deze oefening is gebaseerd op [de tentamenopdracht van CT1000S Structural Mechanics op 14 april 2025](https://oit.tudelft.nl/CT1000/2024/week_30/session/intro.html#exam-assignment-3-continuum-mechanics) {cite:p}`CT1000_2024`.

````

# Begeleide oefening 1

Gegeven is de volgende constructie en doorsnede:

:::::{grid-center}

::::{grid-item}
:columns: auto

```{figure} ./lesoefening1_data/constructie.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/continuum
:figclass: sticky-margin
```
::::

::::{grid-item}
:columns: auto

```{figure-start} ./lesoefening1_data/doorsnede.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/continuum
:figclass: sticky-margin
```
Positieve doorsnede
```{figure-end}
```
::::
:::::

Gevraagd is de schuifspanningsverdeling op een positieve snede in staaf $\rm{CD}$ net links van $\rm{D}$.

<!-- Converted from https://tudelft.h5p.com/content/1292779192165205097/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps

Bepaal de dwarskracht in staaf $\rm{CD}$ net links van $\rm{D}$ volgens het assenstelsel.
---
M[-72]
^^^
?
$V =$  {gap} $\rm{kN}$
---
```

% solution_start

::::{uitwerking}

Som van de momenten om punt $\rm{A}$ geeft:

$$
\begin{align*}
\sum T_{\rm{A}} &= 0 \\
+ B_{\rm{v}} \cdot 6 - 24 \cdot 6 \cdot 6 &= 0 \\
B_{\rm{v}} &= 144 \ \rm{kN} \left( \uparrow \right)
\end{align*}
$$

Verticaal en horizontaal evenwicht geeft:

$$
\begin{align*}
A_{\rm{v}} &= 0 \ \rm{kN}  \\
A_{\rm{h}} &= 0 \ \rm{kN}
\end{align*}
$$

Dit geeft dat de pendelstaven $\rm{AC}$ en $\rm{AB}$ nul staven zijn. De overige snede krachten kunnen bijvoorbeeld worden berekend met knoopevenwicht. Beginnend bij knoop $\rm{B}$ en vervolgens knoop $\rm{C}$ en $\rm{D}$ geeft dit de volgende snede krachten:

```{figure} ./lesoefening1_data/constructie_FBD.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/continuum
```

Alleen staaf $\rm{CD}$ is dus geen pendelstaaf, aangezien de staaf wordt belast door de q-last.

::::

% solution_end

<!-- Converted from https://tudelft.h5p.com/content/1292779202594208307/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps

Bepaal de doorsnedegrootheden

---
M[10800]
M[200]
MRPE[108.0432;0.025;3]
^^^
?
- $A =$ {gap} $\rm{mm^2}$
- $\Delta z_{\rm{N.C.}} =$ {gap} $\rm{mm}$
- $I_{zz} \approx$  {gap} $ \cdot 10^6 \, \rm{mm}^4$
---
```

% solution_start

::::{uitwerking}

$$
\begin{align*}
A &= 3 \cdot 300 \cdot 12 = 10800 \ \rm{mm^2}\\
\Delta z_{\rm{N.C.}} &= \frac{(12 \cdot 300)\cdot 300 + 2 \cdot (12 \cdot 300)\cdot 150}{3 \cdot 12 \cdot 300} = 200 \ \rm{mm}\\
I_{zz} &= \frac{12^3 \cdot 300}{12} + 300 \cdot 12 \cdot 100^2 + 2 \cdot \left( \frac{12 \cdot 300^3}{12} + 12 \cdot 300 \cdot 50^2 \right) = 108043200 \, \rm{mm}^4 \approx 108 \cdot 10^6 \, \rm{mm}^4
\end{align*}
$$

::::

% solution_end

::::

:::::{exercise}
Schets het verloop van de schuifspanningen op de positieve doorsnede inclusief richtingen
:::::

::::{antwoord}

```{figure} ./lesoefening1_data/spanningen.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Is je tekening correct?
---
[x] Een spanning van $0$ in het midden van het horizontale gedeelte
[x] Een spanning van $0$ op de uiteindes van het verticale gedeelte
[x] Een lineair verloop op het horizontale gedeelte
[x] Een parabolisch verloop op het verticale gedeelte
[x] Maximale spanningen ter hoogte van het normaalkrachtencentrum
---
:::

::::

<!-- Converted from https://tudelft.h5p.com/content/1292779206036944887/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps


Bepaal de absolute waarde van de schuifspanning op in staaf $\rm{CD}$ net links van $\rm{D}$ in punt $\rm{E}$ en de maximale waarde. 

---
MRPE[9.996001599,0.025;3]
MRPE[13.32800213,0.025;3]
^^^
?
$\tau_{\rm{E}} \approx$ {gap} $\rm{MPa}$
$\tau_{\rm{max}} \approx$ {gap} $\rm{MPa}$
---
```

% solution_start

::::{uitwerking}

$$
\begin{align*}
S_{z}^{\rm{a}} &= 2 \cdot (12 \cdot 300 \cdot 50) = 360000 \, \rm{mm}^3 \\
\tau &= \frac{-72000 \cdot 360000}{(2 \cdot 12)\cdot 108 \cdot 10^6} \approx -10 \, \rm{MPa}
\end{align*}
$$

::::

% solution_end

:::::{exercise}
Teken het verloop van de schuifspanningen op de doorsnede inclusief de waardes op de karakteristieke punten. Je hoeft de richting van de schuifspanning niet aan te geven.
:::::

::::{antwoord}

```{figure} ./lesoefening1_data/spanningen_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Is je tekening correct?
---
[x] Een spanning van $0$ in het midden van het horizontale gedeelte
[x] Een spanning van $0$ op de uiteindes van het verticale gedeelte
[x] Een lineair verloop op het horizontale gedeelte
[x] Een parabolisch verloop op het verticale gedeelte
[x] Maximale spanning van $\approx 13.3$ $\rm{MPa}$ ter hoogte van het normaalkrachtencentrum
[x] Spanning van $\approx 10.0$ $\rm{MPa}$ ter hoogte van punt $\rm{E}$
[x] Spanningen lopen in de richting van de delen.
[x] Spanningen lopen naar buiten en omhoog
---
:::

::::