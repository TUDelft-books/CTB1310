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

