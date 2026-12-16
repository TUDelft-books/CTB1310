````{bronvermelding}
Deze oefening is gebaseerd op [deze oefening uit het online boek van het vak CTS1000 Structural Mechanics op de Technische Universiteit Delft](https://oit.tudelft.nl/CT1000/2025/week_14/session_3/intro.html) {cite:p}`CT1000_2025`.

````

# Begeleide oefening 2

Gegeven is de volgende constructie en doorsnede in $\rm{D}$. Het is een versimpeld model van de [Prinses Amaliabrug, een fietsbrug in Dordrecht](https://www.ad.nl/dordrecht/zes-tips-om-het-hoofd-koel-te-houden~a2c4481b5/).

::::{grid-center} 2

:::{grid-item}
:columns: auto

```{figure-start} ./lesoefening2_data/constructie.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/failure_criteria
```

- De verdeelde belasting grijpt aan in het midden van de doorsnede.
- De $14.32\,\rm{kN}$ grijpt aan in $y=-2 \,\rm{m}$.
- De oplegreactie bij $A$ grijpt aan in $y=-2 \,\rm{m}$.
- De oplegreactie bij $B$ grijpt aan in zowel $y=-2 \,\rm{m}$ als $y=+2 \,\rm{m}$.

```{figure-end}
```

:::

:::{grid-item}
:columns: auto

```{figure} ./lesoefening2_data/doorsnede.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/failure_criteria
```
:::

::::

Waarvoor de wringspanningen ten gevolge van verwringing gevraagd zijn net rechts van $\rm{D}$.

<!-- Converted from https://tudelft.h5p.com/content/1292807871152412697/embed; review before publishing. -->
```{question-multiple-choice}
:variant: single-select
:columns: 1

Wat weet je over de plek van het dwarskrachtencentrum?

---
[ ] Niks
> Zijn er symmetrieassen?
[x] Alleen dat dit op de verticale symmetrieas ligt
[ ] Alleen dat dit op de horizontale symmetrieas ligt
[ ] Dat die in het midden van de doorsnede ligt.
> In de y-richting zal je de werklijn van de resultante moeten bepalen om de locatie van het dwarskrachtencentrum in z-richting de bepalen.
---
```

% solution_start

::::{uitwerking}

...

::::

% solution_end

:::::{exercise}

Gegeven zijn twee 3D-weergaves van de constructie

::::{grid-center} 2 2 2 2

:::{grid-item}
:columns: auto

```{figure-start} ./lesoefening2_data/optie1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/failure_criteria
```

Optie 1

```{figure-end}
```

:::

:::{grid-item}
:columns: auto

```{figure-start} ./lesoefening2_data/optie2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/failure_criteria
```

Optie 2

```{figure-end}
```

:::

::::

<!-- Converted from https://tudelft.h5p.com/content/1292821619216463787/embed; review before publishing. -->
```{question-multiple-choice-inline}
:variant: single-select
:columns: 1

Welke van de volgende plaatjes toont/tonen de goede 3D weergave van de constructie?

---
[ ] Optie 1 met de oplegreactie bij $\rm{A}$ en de kracht van $14.32 \, \rm{kN}$ linksonder de staafas
[x] Optie 2 met de oplegreactie bij $\rm{A}$ en de kracht van $14.32 \, \rm{kN}$ rechtsbove de staafas
---
```

:::::

<!-- Converted from https://tudelft.h5p.com/content/1292807709202966287/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps
Bepaal de oplegreacties. Houdt het assenstelsel aan voor de positieve richtingen.

---
MAP[-391;0.5]
^^^
?
$A_z \approx$ {gap} $\rm{kN}$
---
```

% solution_start

::::{uitwerking}

...

::::

% solution_end

<!-- Converted from https://tudelft.h5p.com/content/1292807712204917507/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps


Bepaal de snedekrachten. Houdt het assenstelsel aan voor de positieve richtingen.

---
M[0]
M[0]
MAP[-1406;0.5]
M[0]
MAP[-783;0.5]
MAP[8;0.5]
MAP[-783;0.5]
MAP[-811;0.5]
M[0]
MAP[-811;0.5]
^^^
?
- $M_{z,\rm{C}} =$ {gap} $\rm{kNm}$
- $M_{t,\rm{C}} =$ {gap} $\rm{kNm}$
- $M_{z,\rm{A}} \approx$ {gap} $\rm{kNm}$
- $M_{t,\rm{A}}^{\rm{AC}} =$ {gap} $\rm{kNm}$
- $M_{t,\rm{A}}^{\rm{AD}} \approx$ {gap} $\rm{kNm}$
- $M_{z,\rm{D}} \approx$ {gap} $\rm{kNm}$
- $M_{t,\rm{D}}^{\rm{AD}} \approx$ {gap} $\rm{kNm}$
- $M_{t,\rm{D}}^{\rm{BD}} \approx$ {gap} $\rm{kNm}$
- $M_{z,\rm{B}} =$ {gap} $\rm{kNm}$
- $M_{t,\rm{B}} \approx $ {gap} $\rm{kNm}$
---
```

% solution_start

::::{uitwerking}

...

::::

% solution_end

<!-- Converted from https://tudelft.h5p.com/content/1292807713455844057/embed; review before publishing. -->
```{question-multiple-choice}
:variant: single-select
:columns: 1

Voor de getekende doorsnede, wat wordt de richting van de schuifspanning ten gevolge van wringing op een positieve doorsnede net rechts van $\rm{D}$?

---
[ ] Van $y$ naar $z$
[x] Van $z$ naar $y$
> Inderdaad, we hebben een negatief inwendig wringend moment. Deze werkt op onze positieve doorsnede van $z$ naar $y$
---
```

% solution_start

::::{uitwerking}

...

::::

% solution_end

<!-- Converted from https://tudelft.h5p.com/content/1292807721415937837/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps


Wat is de schuifspanning net rechts van D ten gevolge van wringing?

---
MAP[3.3;0.05]
MAP[12;0.5]
^^^
?
- $A_{\rm{m}} =$ {gap}  $\rm{m}^2$
- $\left| \tau_{\rm{net} \, \rm{rechts} \, \rm{van} \, \rm{D}}  \right| =$ {gap} $\rm{MPa}$
---
```

% solution_start

::::{uitwerking}

...

::::

% solution_end