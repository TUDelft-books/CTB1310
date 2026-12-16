````{bronvermelding}
Deze oefening is gebaseerd op [deze oefening uit het online boek van het vak CTS1000 Structural Mechanics op de Technische Universiteit Delft](https://oit.tudelft.nl/CT1000/2025/week_14/session_2/intro.html) {cite:p}`CT1000_2025`.

````

# Begeleide oefening 2

Gegeven is de volgende constructie en doorsnede.

::::{grid-center} 2

:::{grid-item}
:columns: auto

```{figure-start} ./lesoefening2_data/constructie.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```

De uitwendige krachten en oplegreacties grijpen aan in het midden van de doorsnede.

```{figure-end}
```

:::

:::{grid-item}
:columns: auto

```{figure} lesoefening2_data/doorsnede.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```
:::

::::

Waarvoor de normaalspanningen en schuifspanningen zijn gevraagd op het punt waar de schuifspanningen maximaal zijn.

<!-- Converted from https://tudelft.h5p.com/content/1292808797014360677/embed; review before publishing. -->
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

<!-- Converted from https://tudelft.h5p.com/content/1292808793506568347/embed; review before publishing. -->
```{question-multiple-choice}
:variant: multiple-select
:columns: 2 2 4 4

In welke doorsnede(s) is/zijn de schuifspanningen maximaal?

---
[ ] B
> Hier is de schuifspanning gelijk aan 0.
[ ] C
> Hier is de schuifspanning ten gevolge van de kromming maximaal, maar er komt verder naar rechts nog schuifspanning ten gevolge van verwringing bij.
[x] D
[x] A
---
```

<!-- Converted from https://tudelft.h5p.com/content/1292808797773426397/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps

Bepaal de relevante snedekrachten

---
M[4.5]
M[15.75]
^^^
?
- $\left| V \right| =$ {gap} $\rm{kN}$
- $\left| M_{\rm{t}} \right| =$ {gap} $\rm{kNm}$
---
```

<!-- Converted from https://tudelft.h5p.com/content/1292808814792328207/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps

Bepaal de doorsnedegrootheden

---
MAP[49;0.5]
MAP[37;0.5]
MAP[36'0.5]
^^^
?
- $\bar z_{\rm{N.C.}} \approx$ {gap} $\rm{mm}$
- $I_{zz} \approx$ {gap} $\cdot 10^6 \, \rm{mm}^4$
- $I_{\rm{t}} \approx$ {gap} $\cdot 10^4 \, \rm{mm}^4$
---
```


<!-- Converted from https://tudelft.h5p.com/content/1292808816765398657/embed; review before publishing. -->
```{question-short-answer}
:variant: gaps


Bepaal de spanningen daar waar de buig + wringspanningen maximaal is.

---
MAP[1;0.5]
MAP[48;0.5]
M[0]
^^^
?
- $\tau_{\rm{t.g.v.} \, \rm{kromming}} \approx$ {gap} $\rm{MPa}$
- $\tau_{\rm{t.g.v.} \, \rm{wringing}} \approx$ {gap} $\cdot 10 \, \rm{MPa}$
- $\sigma =$ {gap} $\rm{MPa}$
---
```


<!-- Converted from https://tudelft.h5p.com/content/1292808826295748657/embed; review before publishing. -->
````{question-multiple-choice}
:variant: multiple-select
:columns: 2 4 4 8

Waar zijn de schuifspanningen maximaal voor een negatieve doorsnde?

```{figure} ./lesoefening2_data/opties.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```

Geef aan op welke plek/plekken de schuifspanning maximaal is.

---
[ ] E
[x] F
[ ] G
[ ] H
[ ] I
[x] J
[ ] K
[ ] L
---
````
