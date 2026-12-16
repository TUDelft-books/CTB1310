````{bronvermelding}
Deze oefening is gebaseerd op [deze oefening uit het online boek van het vak CTS1000 Structural Mechanics op de Technische Universiteit Delft](https://oit.tudelft.nl/CT1000/2025/week_12/session_1/intro.html) {cite:p}`CT1000_2025`.

````

# Begeleide oefening 2

Gegeven is de volgende constructie en doorsnede:

```{figure} ./lesoefening2_data/constructie.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```

Gevraagd is de schuifspanningsverdeling op een positieve snede in de ligger.

:::::{exercise}

Gegeven zijn zes mogelijke schuifspanningsverdelingen.

```{figure} ./lesoefening2_data/varianten.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```

<!-- Converted from https://tudelft.h5p.com/content/1292779162260344597/embed; review before publishing. -->
```{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Welk schuifspanningsverloop kan juist zijn?

---
[ ] Variant 1
> De schuifspanningen moeten in de richting van de wand lopen
[ ] Variant 2
> Dit schuifspanningsverloop hoort bij wringing, wat later in dit vak nog behandeld zou worden.
[ ] Variant 3
> De schuifspanningen in de horizontale delen zijn niet gelijk aan 0.
[ ] Variant 4
> De schuifspanning moeten in de richting van de wanden lopen
[ ] Variant 5
> Het schuifspanningsverloop moet gekromd zijn om de schuine zijde en lineair op de horizontale zijde. Daarnaast moet de spanning in het midden gelijk zijn aan 0.
[x] Variant 6
---
```

:::::

% solution_start

::::{uitwerking}

Variant 6 is correct. De dwarskracht werkt in z-richting, dus linear schuifsspanning verloop in y-richting en parabolisch in z-richting. $S_{z}^{\rm{a}}$ is nul voor een snede bij $y=0$ onderin en boven het profiel. De schuifspanning is maximaal ter hoogte van $\rm{N.C.}$

::::

% solution_end

:::::{exercise}

Bepaal de doorsnedegrootheden

<!-- Converted from https://tudelft.h5p.com/content/1292779169041444447/embed; review before publishing. -->
```{question-short-answer-inline}
:variant: gaps

Check je resultaten. Rond af op gehele getallen

---
MAP[7227;0.025]
MAP[121;0.025]
MAP[901;0.025]
^^^
?
- $A \approx$ {gap} $\rm{mm}^2$
- $\bar{z}_{\rm{N.C.}} \approx$  {gap} $\rm{mm}$
- $I_{\rm{zz}} \approx$ {gap} $\cdot 10^5 \, \rm{mm}^4$
---
```

:::::

% solution_start

::::{uitwerking}

Voor de $I_{zz}$ berekening zijn de schuine delen berekend als trapezium. De lengte in $y$-richting voor de berekening van het eigen traagheidsmoment is dan $7 \cdot \sqrt{10}/3$, zoals wordt uitgelegd met de onderstaande afbeelding:

```{figure} ./lesoefening2_data/Dikte_uitleg.svg
:width: 50%
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```

De doorsnedegrootheden zijn als volgt berekend:

$$
\begin{align*}
A &= 100 \cdot 7 + 300 \cdot 7 + 2 \cdot \left(100 \cdot \sqrt{10} \cdot 7 \right) \approx 7227 \ \rm{mm}^2 \\
\bar{z}_{\rm{N.C.}} &= \frac{100 \cdot 7 \cdot 300 + 2 \cdot \left(100 \cdot \sqrt{10} \cdot 7 \cdot 150 \right)}{7227} \approx 121 \ \rm{mm}\\
I_{zz} &= \frac{300 \cdot 7^3}{12} + 300 \cdot 7 \cdot 121^2 + 2 \cdot \left( \frac{7 \cdot \sqrt{10}/3 \cdot 300^3}{12} + 7 \cdot \sqrt{300^2 + 100^2} \cdot (150 - 121)^2 \right) + \frac{100 \cdot 7^3}{12} + 100 \cdot 7 \cdot (300 - 121)^2 \approx 901 \cdot 10^5 \ \rm{mm}^4
\end{align*}
$$
::::

% solution_end

:::::{exercise}

Bepaal de maximale schuifspanning in de bovenflens, onderflens en het lijf.

<!-- Converted from https://tudelft.h5p.com/content/1292779172064134117/embed; review before publishing. -->
```{question-short-answer-inline}
:variant: gaps

Check je resultaten. Rond af op gehele getallen.

---
MAP[254.1;0.025]
MRP[40;0.5]
MAP[125.3;0.025]
MRP[20;0.5]
MAP[362;0.025]
MRP[57;0.5]
^^^
?
- $\left| S^{\rm{a}}_{z,\rm{bovenflens}} \right| =$ {gap} $\rm{cm}^3$
- $\left|\tau_{\rm{bovenflens}}  \right| \approx$ {gap} $\rm{MPa}$
- $\left| S^{\rm{a}}_{z,\rm{onderflens}} \right| = $ {gap} $\rm{cm}^3$ 
- $\left| \tau_{\rm{onderflens}} \right| \approx$ {gap} $\rm{MPa}$
- $\left| S^{\rm{a}}_{z,\rm{lijf}} \right| \approx$ {gap} $\rm{cm}^3$
- $\left| \tau_{\rm{lijf}}\right|  \approx $ {gap} $\rm{MPa}$
---
```

:::::

% solution_start

::::{uitwerking}

Voor de bovenflens geldt:

$$
\begin{align*}
\left| S_{z,\rm{bovenflens}}^{\rm{a}} \right| &= 7 \cdot 300 \cdot 121^2 = 254100 \, \rm{mm}^3 = 254.1 \, \rm{cm}^3 \\
\left| \tau_{\rm{bovenflens}} \right| &= \frac{200000 \cdot 254100}{(7 \cdot 2)\cdot 901 \cdot 10^5} \approx 40 \, \rm{MPa}
\end{align*}
$$

Voor de onderflens geldt:

$$
\begin{align*}
\left| S_{z,\rm{onderflens}}^{\rm{a}} \right| &= 7 \cdot 300 \cdot 121^2 = 125300 \, \rm{mm}^3  = 125.3 \, \rm{cm}^3 \\
\left| \tau_{\rm{onderflens}} \right| &= \frac{200000 \cdot 125300}{(7 \cdot 2)\cdot 901 \cdot 10^5} \approx 20 \, \rm{MPa}
\end{align*}
$$

Voor het lijf geldt:

$$
\begin{align*}
\left| S_{z,\rm{lijf}}^{\rm{a}} \right| &= \left| S_{z,\rm{bovenflens}}^{\rm{a}} \right| + 2 \cdot (7 \cdot \sqrt{10}/3 \cdot 121 \cdot 121/2) \approx 362131 \, \rm{mm}^3 \approx 362 \, \rm{cm}^3 \\
\left| \tau_{\rm{lijf}} \right| &= \frac{200000 \cdot 362131}{(7 \cdot 2)\cdot 901 \cdot 10^5} \approx 57 \, \rm{MPa}
\end{align*}
$$

::::

% solution_end
