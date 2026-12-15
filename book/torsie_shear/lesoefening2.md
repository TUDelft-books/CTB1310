````{bronvermelding}
Deze oefening is gebaseerd op [deze oefening uit het online boek van het vak CTS1000 Structural Mechanics op de Technische Universiteit Delft](https://oit.tudelft.nl/CT1000/2025/week_14/session_2/intro.html) {cite:p}`CT1000_2025`.

````

# Begeleide oefening 2

Gegeven is de volgende constructie en doorsnede.

::::{grid} 2

:::{grid-item}

```{figure-start} ./lesoefening2_data/constructie.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```

De uitwendige krachten en oplegreacties grijpen aan in het midden van de doorsnede.

```{figure-end}
```

:::

:::{grid-item}

```{figure} lesoefening2_data/doorsnede.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```
:::

::::

Waarvoor de normaalspanningen en schuifspanningen zijn gevraagd op het punt waar de schuifspanningen maximaal zijn.

:::::{exercise}

```{h5p} https://tudelft.h5p.com/content/1292808797014360677/embed
```

:::::

:::::{exercise}

```{h5p} https://tudelft.h5p.com/content/1292808793506568347/embed
```

:::::

:::::{exercise}

Bepaal de relevante snedekrachten

```{h5p} https://tudelft.h5p.com/content/1292808797773426397/embed
```

:::::

% solution_start

::::{uitwerkingen}

De dwarskracht is afkomstig van de lineare q-last, deze is:
$$
\begin(align*)
V = 0.5 \cdot 9 \cdot 1 = 4.5 \rm{kN}
\end{align*}
$$

Voor het torsie moment kijken we naar het linear verdeelde moment, deze is:
$$
\begin{align*}
M_t = 0.5 \cdot 7 \cdot 4.5 = 16.75 \rm{kNm}
\end{align*}
$$

::::

:::::{exercise}

Bepaal de doorsnedegrootheden

```{h5p} https://tudelft.h5p.com/content/1292808814792328207/embed
```

:::::

% solution_start

::::{uitwerkingen}

Doordat de doorsnede symmetrisch is in het x, z vlak ligt het dwarskrachtencentrum op deze as. Dus $\bar{y} = 0$.

Voor $\bar{z}$ t.o.v. de bovenzijde komen we op het volgende uit:
$$
\begin{align*}
\bar{z} = \frac{(420 \cdot 11) \cdot 0 + 2 \cdot (200 \cdot 11) \cdot 100}{420 \cdot 11 + 2 \cdot (200 \cdot 11)} = \frac{2000}{41} = 48.78 \rm{mm}
\end{align*}
$$

:::::

:::::{exercise}

Bepaal de spanningen daar waar de totale schuifspanning maximaal is.

```{h5p} https://tudelft.h5p.com/content/1292808816765398657/embed
```

:::::

:::::{exercise}

Waar zijn de schuifspanningen maximaal voor een negatieve doorsnde?

```{figure} ./lesoefening2_data/opties.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```

```{h5p} https://tudelft.h5p.com/content/1292808826295748657/embed
```

:::::
