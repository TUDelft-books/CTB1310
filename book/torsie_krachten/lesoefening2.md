````{bronvermelding}
Deze oefening is gebaseerd op [deze oefening uit het online boek van het vak CT1000S Structural Mechanics op de Technische Universiteit Delft](https://oit.tudelft.nl/CT1000/2024/week_13/session_3/intro.html#exercise-internal-forces-and-displacement-due-to-torsion) {cite:p}`CT1000_2024`.

````

# Begeleide oefening 3

Gegeven is de volgende constructie en een willekeurige doorsnede met bekend dwarskrachtencentrum.:

```{figure-start} ./lesoefening2_data/constructie.svg
---
align: center
class: sticky-margin
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
```

Verdeelde belasting grijpt aan op $y=0$

```{figure-end}
```

Waarvan je de wringende momentenlijn moet bepalen.

:::::{exercise}

Gegeven zijn drie 2D-weergaves van de constructie

```{figure} ./lesoefening2_data/opties.svg
---
align: center
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```

<!-- Converted from https://tudelft.h5p.com/content/1292760477571217987/embed; review before publishing. -->
```{question-multiple-choice-inline}
:variant: single-select
:columns: 1

Welke van de volgende plaatjes toont het goede vrijlichaamsschema waarmee de oplegreacties kunnen worden bepaald?

---
[ ] Optie 1 zonder verdeelde wringende belasting
> De verdeelde belasting treedt op naast het dwarskrachtencentrum, dus er is ook een verdeeld wringend moment.
[ ] Optie 2 met verdeelde positieve wringende momenten
> Zorgt het verdeelde wringende moment voor wringing van y naar z of van z naar y? Welke richting is dat met je rechterhandregel?
[x] Optie 3 met verdeelde negatieve wringende momenten
---
```

:::::

% solution_start

::::{uitwerking}

Optie 3 is correct:

De verdeelde belasting werkt naast het dwarskrachtencentrum, dus dit veroorzaakt een wringend moment van $z$ naar $y$. De rechterhandregel geeft dan een vectorpijl in de negatieve $x$-richting.

::::

% solution_end

:::::{question-short-answer}

Wat weet je over de vorm van de wringende momentenlijn.

---
DS[constant; {lineair}; parabolisch]
> De constante verdeelde belasting treedt op naast het dwarskrachtencentrum, dus het inwendig wringend moment neemt over de lengte met telkens dezelfde groei.
DS[{0}; een nog onbekende waarde]
> Dit is een vrij uiteinde, dus het inwendig wringend moment is gelijk aan 0.
DS[geen sprong; {een sprong}]
> De puntlasten zorgen voor een uitwendig wringend moment, wat een sprong veroorzaakt inde wringende momentenlijn.
^^^
?
- De wringende momentenlijn verloopt tussen de punten $\rm{A}$ en $\rm{B}$, $\rm{B}$ en $\rm{C}$, etc {gap}.
- In $\rm{C}$ is het wringend moment gelijk aan {gap}.
- Rondom de punten $\rm{B}$ en $\rm{A}$ maakt het wringende moment {gap}.

---

:::::

% solution_start

::::{uitwerking}

De wringende momentenlijn verloopt tussen de punten $\rm{A}$ en $\rm{B}$, $\rm{B}$ en $\rm{C}$ *linear*: de constante verdeelde belasting treedt op naast het dwarskrachtencentrum, dus dat zorgt voor een lineair verlopende wringende momentenlijn.

In $\rm{C}$ het wringend moment is gelijk aan *een nog onbekende waarde*: dit uiteinde is geen vrij uiteinde.

Rondom de punten $\rm{A}$ en $\rm{B}$, het wringende moment maakt *een sprong*: de uitwendige geconcentreerde wringende momenten zorgen voor een uitwendig wringend moment, wat een sprong veroorzaakt inde wringende momentenlijn.

::::

% solution_end

<!-- Converted from https://tudelft.h5p.com/content/1292760481373833897/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps


Bepaal de wringend momentenlijn.

---
M[0]
M[200]
M[400]
M[0]
M[200]
M[400]
^^^
?
- $M_{\rm{t}} \left( \rm{C} \right) =$ {gap} $\rm{Nm}$
- $M_{\rm{t}} \left( \rm{halverwege \, C \, en\, B} \right) =$ {gap} $\rm{Nm}$
- $M_{\rm{t}} \left( \rm{net \, links \, van \, B} \right) =$ {gap} $\rm{Nm}$
- $M_{\rm{t}} \left( \rm{net \, rechts \, van\, B} \right) =$ {gap} $\rm{Nm}$
- $M_{\rm{t}} \left( \rm{halverwege \, B \, en \, A} \right) =$ {gap} $\rm{Nm}$
- $M_{\rm{t}} \left( \rm{A} \right) =$ {gap} $\rm{Nm}$
---
```

% solution_start

::::{uitwerking}

Het wringend moment halverwege $\rm{C}$ en $\rm{B}$:

```{figure} ./lesoefening2_data/Snede_CB_halverwege.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
```
$$
\begin{align*}
\sum T_{\rm{BC}} &= 0 \\
M_{\rm{t}}^{\rm{BC} \, \rm{halverwege}} - 100 \cdot 2 &= 0 \\
M_{\rm{t}}^{\rm{BC} \, \rm{halverwege}} &= 200 \, \rm{Nm} \left( \twoheadleftarrow \mid \twoheadrightarrow \right)
\end{align*} 
$$

Het wringend moment net links van $\rm{B}$:

```{figure} ./lesoefening2_data/Snede_B_links.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
```
$$
\begin{align*}
\sum T_{\rm{BC}} &= 0 \\
M_{\text{t}}^{\rm{B} \, \rm{links}} - 100 \cdot 4 &= 0 \\
M_{\text{t}}^{\rm{B} \, \rm{links}} &= 400 \, \rm{Nm} \left( \twoheadleftarrow \mid \twoheadrightarrow \right)
\end{align*}
$$

Het wringend moment net rechts van $\rm{B}$:
```{figure} ./lesoefening2_data/Snede_B_rechts.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
```
$$
\begin{align*}
\sum T_{\text{BC}} &= 0 \\
M_{\rm{t}}^{\rm{B} \, \rm{rechts}} - 100 \cdot 4 + 400 &= 0 \\
M_{\rm{t}}^{\rm{B} \, \rm{rechts}} &= 0 
\end{align*} 
$$

Het wringend moment halverwege $\rm{B}$ en $\rm{A}$:

```{figure} ./lesoefening2_data/Snede_AB_halverwege.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
```
$$
\begin{align*}
\sum T_{\text{AC}} &= 0 \\
M_{\rm{t}}^{\rm{AB} \, \rm{halverwege}} - 100 \cdot 6 + 400 &= 0 \\
M_{\rm{t}}^{\rm{AB} \, \rm{halverwege}} &= 200 \, \rm{Nm} \left( \twoheadleftarrow \mid \twoheadrightarrow \right)
\end{align*} 
$$

Het wringend moment in $\rm{A}$:

```{figure} ./lesoefening2_data/Moment_A.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
```
$$
\begin{align*}
\sum T_{\text{AC}} &= 0 \\
M_{\rm{t}}^{\rm{A}} - 100 \cdot 8 + 400 &= 0 \\
M_{\rm{t}}^{\rm{A}} &= 400 \, \rm{Nm} \left( \twoheadleftarrow \mid \twoheadrightarrow \right)
\end{align*} 
$$

De wringende momentenlijn ziet er dan als volgt uit:
```{figure} ./lesoefening2_data/Mt-line.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
```

::::

% solution_end
