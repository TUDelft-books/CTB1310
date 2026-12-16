````{bronvermelding}
Deze oefening is gebaseerd op [deze oefening uit het online boek van het vak CT1000S Structural Mechanics op de Technische Universiteit Delft](https://oit.tudelft.nl/CT1000/2024/week_30/session/intro.html#exam-assignment-3-continuum-mechanics) {cite:p}`CT1000_2024`.

````

# Begeleide oefening 1

Gegeven is de volgende constructie en doorsnede:

```{figure} ./lesoefening1_data/constructie.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/continuum
```

Gevraagd is de normaal- en schuifspanning op een positieve snede in staaf $\rm{CD}$ net links van $\rm{D}$ in punt $\rm{E}$.

<!-- Converted from https://tudelft.h5p.com/content/1292779192165205097/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps

Bepaal de snedekrachten in staaf $\rm{CD}$ net links van $\rm{D}$ volgens het assenstelsel.
---
M[54]
M[0]
M[-72]
^^^
?
- $N =$ {gap} $\rm{kN}$
- $M =$ {gap} $\rm{kNm}$
- $V =$  {gap} $\rm{kN}$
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
MRPE[108.043200;0.025;3]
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

:::::{exercise}

Bepaal de normaalspanning en schuifspanning op een positieve snede in staaf $\rm{CD}$ net links van $\rm{D}$ in punt $\rm{E}$. Geef een positief antwoord voor een trekspanning en een positief antwoord voor een schuifspanning die omlaag wijst.

<!-- Converted from https://tudelft.h5p.com/content/1292779206036944887/embed; review before publishing. -->
```{question-short-answer-inline}
:variant: gaps


Check je resultaten. Rond af op gehele getallen

---
M[5]
MRP[-10,0.5]
^^^
?
- $\sigma =$ {gap} $\rm{MPa}$
- $\tau \approx$ {gap} $\rm{MPa}$
---
```

:::::

% solution_start

::::{uitwerking}

$$
\begin{align*}
\sigma &= \frac{54000}{10800} = 5 \, \rm{MPa} \\
S_{z}^{\rm{a}} &= 2 \cdot (12 \cdot 300 \cdot 50) = 360000 \, \rm{mm}^3 \\
\tau &= \frac{-72000 \cdot 360000}{(2 \cdot 12)\cdot 108 \cdot 10^6} \approx -10 \, \rm{MPa}
\end{align*}
$$

::::

% solution_end
