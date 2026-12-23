````{bronvermelding}
Deze oefening is gebaseerd op [de les van CTS1000 Structural Mechanics op 17 november 2025](https://oit.tudelft.nl/CT1000/2025/week_12/session_1/intro.html) {cite:p}`CT1000_2025`.

````

# Begeleide oefening 2

Gegeven is de volgende constructie en doorsnede:

:::::{grid-center}

::::{grid-item}
:columns: auto

```{figure} ./lesoefening2_data/constructie.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
:figclass: sticky-margin
```
::::

::::{grid-item}
:columns: auto

```{figure-start} ./lesoefening2_data/doorsnede.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
:figclass: sticky-margin
```
Dunwandige, positieve doorsnede
```{figure-end}
```
::::
:::::

Gevraagd is de schuifspanningsverdeling op een positieve snede in de ligger.

:::::{exercise}

Gegeven zijn een aantal schuifspanningsverdelingen.

::::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Waarom is dit schuifspanningsverloop niet juist?

```{figure} ./lesoefening2_data/variant_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```

---
[ ] $h$ is niet veel groter dan $b$
> Deze aanname is bij dunwandige doorsnedes altijd geldig.
[ ] Er zijn spanningen getekend in een knooppunt van verschillende delen of (plotselinge) overgang in breedte
> Dit criterium is niet van toepassing op dunwandige doorsnedes.
[x] Spanningen zijn het gevolg van een afschuifvlak die niet loodrecht op de randen staat.
> Exact, wat voor dunwandige doorsnedes ook impliceert dat de schuifspanningen niet in de richting van de wand lopen.
[x] Spanningen lopen niet in de richting van de wand.
> Exact, deze eis is voor dunwandige doorsnedes het gevolg van de eis dat het afschuifvlak loodrecht op de randen staat.
[ ] De spanningen op de symmetrieas zijn niet $0$ of in de richting van de symmetrieas.
[ ] De spanningen zijn niet symmetrisch rondom de symmetrieas
[x] Het lineaire / parabolisch verloop van de spanningen is niet correct.
> Exact, voor deze verticale belasting moet het verloop op het horizontale gedeelte lineair zijn.
---

::::

::::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Waarom is dit schuifspanningsverloop niet juist?

```{figure} ./lesoefening2_data/variant_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```

---
[ ] $h$ is niet veel groter dan $b$
> Deze aanname is bij dunwandige doorsnedes altijd geldig.
[ ] Er zijn spanningen getekend in een knooppunt van verschillende delen of (plotselinge) overgang in breedte
> Dit criterium is niet van toepassing op dunwandige doorsnedes.
[ ] Spanningen zijn het gevolg van een afschuifvlak die niet loodrecht op de randen staat.
> Exact, wat voor dunwandige doorsnedes ook impliceert dat de schuifspanningen niet in de richting van de wand lopen.
[ ] Spanningen lopen niet in de richting van de wand.
> Exact, deze eis is voor dunwandige doorsnedes het gevolg van de eis dat het afschuifvlak loodrecht op de randen staat.
[x] De spanningen op de symmetrieas zijn niet $0$ of in de richting van de symmetrieas.
[x] De spanningen zijn niet symmetrisch rondom de symmetrieas
[x] Het lineaire / parabolisch verloop van de spanningen is niet correct.
> Exact, voor deze verticale belasting moet het verloop op de diagonale gedeeltes parabolisch zijn.
^^^
= Goed gedaan! Dit schuifspanningsprofiel hoort bij wringing, wat later in de vak nog wordt behandeld.
---

::::

::::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Waarom is dit schuifspanningsverloop niet juist?

```{figure} ./lesoefening2_data/variant_5.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```

---
[ ] $h$ is niet veel groter dan $b$
> Deze aanname is bij dunwandige doorsnedes altijd geldig.
[ ] Er zijn spanningen getekend in een knooppunt van verschillende delen of (plotselinge) overgang in breedte
> Dit criterium is niet van toepassing op dunwandige doorsnedes.
[ ] Spanningen zijn het gevolg van een afschuifvlak die niet loodrecht op de randen staat.
> Exact, wat voor dunwandige doorsnedes ook impliceert dat de schuifspanningen niet in de richting van de wand lopen.
[ ] Spanningen lopen niet in de richting van de wand.
> Exact, deze eis is voor dunwandige doorsnedes het gevolg van de eis dat het afschuifvlak loodrecht op de randen staat.
[x] De spanningen op de symmetrieas zijn niet $0$ of in de richting van de symmetrieas.
[ ] De spanningen zijn niet symmetrisch rondom de symmetrieas
[x] Het lineaire / parabolisch verloop van de spanningen is niet correct.
> Exact, voor deze verticale belasting moet het verloop op de diagonale gedeeltes parabolisch zijn.
---

::::

:::::

::::::{question-no-input}

Teken het verloop van de schuifspanningen op de doorsnede.

---
=

```{figure} ./lesoefening2_data/variant_6.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```


Is je tekening correct?
- [x] Er zijn spanningen getekend tot aan de knooppunten van verschillende delen
- [x] Spanningen lopen in de richting van de wand.
- [x] De spanningen op de symmetrieas zijn $0$
- [x] De spanningen zijn symmetrisch rondom de symmetrieas
- [x] Het lineaire / parabolisch verloop van de spanningen is correct.

:::{note}
In het stappenplan bepalen we de richting van de spanningen pas aan als we deze hebben uitgerekend. In deze oefening is echter nu al duidelijk wat de richtingen moeten zijn. Mocht je dat nog niet direct zien zou op dit punt in de oefening de volgende tekening ook juist zijn:

```{figure} ./lesoefening2_data/variant_6a.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```

:::

---

::::::


<!-- Converted from https://tudelft.h5p.com/content/1292779169041444447/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps

Bepaal de doorsnedegrootheden

---
MRPE[2800+1400\cdot \sqrt{10};0.025;4]
MRPE[200-25\cdot \sqrt{10};0.025;3]
MRPE[901.13391;0.025;3]
^^^
?
- $A =$ {gap} $\rm{mm}^2$
- $\bar{z}_{\rm{N.C.}} =$  {gap} $\rm{mm}$
- $I_{\rm{zz}} \approx$ {gap} $\cdot 10^5 \, \rm{mm}^4$
---
```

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


<!-- Converted from https://tudelft.h5p.com/content/1292779172064134117/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps
:showanswer:

Bepaal de maximale schuifspanning in de bovenflens, onderflens en het lijf.

---
MRPE[420 - 52.5 \cdot \sqrt{10};0.025;3]
MRPE[40.26362467;0.025;3]
MRPE[70+17.5\cdot \sqrt{10};0.025;3]
MRPE[19.87018127;0.025;3]
MRPE[\cfrac{560}{3} + \cfrac{166.25}{3} \cdot \sqrt{10};0.025;3]
MRPE[57.37367577;0.025;3]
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

::::::{question-no-input}

Teken het verloop van de schuifspanningen op de doorsnede inclusief waardes op de karakteristieke punten en de bijbehorende spanningen.

---
=

```{figure} ./lesoefening2_data/spanningen.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_stresses
```


Is je tekening correct?
- [x] Er zijn spanningen getekend tot aan de knooppunten van verschillende delen
- [x] Spanningen lopen in de richting van de wand.
- [x] De spanningen op de symmetrieas zijn $0$
- [x] De spanningen zijn symmetrisch rondom de symmetrieas
- [x] Het lineaire / parabolisch verloop van de spanningen is correct.
- [x] De waardes zijn aangegeven
- [x] De spanningen loopt van boven naar beneden van binnen naar buiten en weer naar binnen
- [x] De locatie van de maximale spanningen is aangegeven

---

::::::
