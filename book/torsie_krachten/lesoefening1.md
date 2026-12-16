````{bronvermelding}
Deze oefening is gebaseerd op [deze oefening uit het online boek van het vak CT1000S Structural Mechanics op de Technische Universiteit Delft](https://oit.tudelft.nl/CT1000/2024/week_13/session_3/intro.html#exercise-internal-forces-and-displacement-due-to-torsion) {cite:p}`CT1000_2024`.

````

# Begeleide oefening 2

Gegeven is de volgende constructie:

```{figure} ./lesoefening_data/constructie.svg
---
align: center
class: sticky-margin
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```

Waarvan je de wringende momentenlijn moet bepalen.

:::::{exercise}

Gegeven zijn vier 3D-weergaves van de constructie

```{figure} ./lesoefening_data/3D.svg
---
align: center
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```
::::{question-multiple-choice-inline} 
:variant: multiple-select 
:columns: 1

Welke van de volgende plaatjes toont/tonen de goede 3D weergave van de constructie?
---
[x] Optie 1 met de y-as naar linksonder en de verdeelde belasting en oplegging op de x-as.
[ ] Optie 2 met de y-as naar rechtsboven en de verdeelde belasting en oplegging op de x-as.
> Ons assenstelsel is altijd rechtsdraaiend, dus een rotatie van bijvoorbeeld $z$ naar $x$ geeft met de rechterhandregel je duim in de richting van de $y$-as.
[x] Optie 3 met de y-as naar linksonder en de puntlasten op de x-as.
> Je hebt nu het assenstelsel verplaatst, maar dat is niet erg zolang je de wringende momenten nog maar wel uitrekent ten opzichte van het dwarskrachtencentrum, niet op de locatie van het nieuwe assenstelsel
[ ] Optie 4 met de y-as naar rechtsboven en de puntlasten op de x-as.
> Ons assenstelsel is altijd rechtsdraaiend, dus een rotatie van bijvoorbeeld $z$ naar $x$ geeft met de rechterhandregel je duim in de richting van de $y$-as.

---
:::::

:::::{exercise}

Gegeven zijn vier 2D-weergaves van de constructie

```{figure} ./lesoefening_data/2D.svg
---
align: center
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```
::::{question-multiple-choice-inline} 
:variant: single-select
:columns: 1

Welke van de volgende plaatjes toont de goede 2D weergave van de constructie?
---
[x] Optie 1 met negatieve geconcentreerde wringmomenten
[ ] Optie 2 met positieve geconcentreerde wringmomenten
> De wringende momenten zorgen voor een draaiing van $z$ naar $y$ dus dat is een negatief wringend moment.
[ ] Optie 3 met negatief verdeelde wringende momenten
> De puntlasten zorgen voor wringende momenten, niet de verdeelde belasting.
[ ] Optie 4 met positief verdeelde wringende momenten
> De puntlasten zorgen voor wringende momenten, niet de verdeelde belasting.

---
:::::

:::::{question-short-answer}

Wat weet je over de vorm van de wringende momentenlijn?
---
DS[{constant}; lineair; parabolisch]
> De verdeelde belasting treedt op in het dwarskrachtencentrum, dus er is geen verdeelde belasting die zorgt voor wringende momenten.
DS[{0}; een nog onbekende waarde]
> Op het vrije uiteinde werken geen uitwendige wringende momenten, dus de wringende momentenlijn begint op 0.
DS[geen sprong; {een sprong}]
> De puntlasten zorgen voor een uitwendig wringend moment, wat een sprong veroorzaakt inde wringende momentenlijn.
^^^
?
- De wringende momentenlijn verloopt tussen de punten $\rm{A}$ en $\rm{B}$, $\rm{B}$ en $\rm{C}$, etc {gap}.
- In $\rm{E}$ is het wringend moment gelijk aan {gap}.
- Rondom de punten $\rm{B}$, $\rm{C}$, $\rm{D}$ en $\rm{E}$ maakt het wringende moment {gap}.

---

:::::

:::::{question-short-answer}

Bepaal de wringend momentenlijn.
---
M[-360]
M[-240]
M[-120]
M[0]
^^^
?
- $ M_{\rm{t}} \left(\rm{AB}\right) = $ {gap} $ \, \rm{kNm} $
- $ M_{\rm{t}} \left(\rm{BC}\right) = $ {gap} $ \, \rm{kNm} $
- $ M_{\rm{t}} \left(\rm{CD}\right) = $ {gap} $ \, \rm{kNm} $
- $ M_{\rm{t}} \left(\rm{DE}\right) = $ {gap} $ \, \rm{kNm} $

---

:::::

% solution_start

::::{uitwerking}

Het wringend moment tussen $\rm{D}$ en $\rm{DE}$ is nul. $\rm{E}$ is een vrij uiteinde en op deel $\rm{DE}$ werkt geen wringend moment. Het wringend moment voor het deel $\rm{CD}$ is te bepalen met de volgende snede:

```{figure} ./lesoefening_data/Snede_CD.svg
---
align: center
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```
$$
\begin{align*}
\sum T_{\rm{CD}} &= 0 \\
- M_{\rm{t}}^{\rm{CD}} - 120 &= 0 \\
M_{\rm{t}}^{\rm{CD}} &= -120 \ \rm{kNm} \left( \twoheadrightarrow \mid \twoheadleftarrow \right)
\end{align*} 
$$

Een vergelijkbare snede kan worden gemaakt om het wringend moment te vinden in deel $\rm{BC}$:
```{figure} ./lesoefening_data/Snede_BC.svg
---
align: center
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```
$$
\begin{align*}
\sum T_{\rm{BC}} &= 0 \\
- M_{\rm{t}}^{\rm{BC}} - 120 - 120 &= 0 \\
M_{\rm{t}}^{\rm{BC}} &= -240 \ \rm{kNm} \left( \twoheadrightarrow \mid \twoheadleftarrow \right)
\end{align*} 
$$

Het wringend moment in $\rm{AB}$ kan worden gevonden met de volgende snede:

```{figure} ./lesoefening_data/Snede_AB.svg
---
align: center
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```

$$
\begin{align*}
\sum T_{\rm{AB}} &= 0 \\
- M_{\rm{t}}^{\rm{AB}} - 120 - 120 - 120 &= 0 \\
M_{\rm{t}}^{\rm{AB}} &= -360 \ \rm{kNm} \left( \twoheadrightarrow \mid \twoheadleftarrow \right)
\end{align*} 
$$

```{figure} ./lesoefening_data/Mt-line.svg
---
align: center
source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsie2
number:
---
```

::::

% solution_end
