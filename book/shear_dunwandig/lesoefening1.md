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


::::

::::{question-no-input}

Schets het verloop van de schuifspanningen op de doorsnede. Je hoeft de richtingen van de schuifspanningen niet aan te geven.

---
=
```{figure} ./lesoefening1_data/spanningen.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

Is je tekening correct?
- [ ] Een spanning van $0$ in het midden van het horizontale gedeelte
- [ ] Een spanning van $0$ op de uiteindes van het verticale gedeelte
- [ ] Een lineair verloop op het horizontale gedeelte
- [ ] Een parabolisch verloop op het verticale gedeelte
- [ ] Maximale spanningen ter hoogte van het normaalkrachtencentrum

---

::::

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


::::{question-no-input}

Schets het verloop van de schuifspanningen op de positieve doorsnede inclusief richtingen

---
=
```{figure} ./lesoefening1_data/spanningen_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

Is je tekening correct?
- [ ] Een spanning van $0$ in het midden van het horizontale gedeelte
- [ ] Een spanning van $0$ op de uiteindes van het verticale gedeelte
- [ ] Een lineair verloop op het horizontale gedeelte
- [ ] Een parabolisch verloop op het verticale gedeelte
- [ ] Maximale spanning van $\approx 13.3$ $\rm{MPa}$ ter hoogte van het normaalkrachtencentrum
- [ ] Spanning van $\approx 10.0$ $\rm{MPa}$ ter hoogte van punt $\rm{E}$
- [ ] Spanningen lopen in de richting van de delen.
- [ ] Spanningen lopen naar buiten en omhoog

---

::::