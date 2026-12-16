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

::::{uitwerking}

De dwarskracht is afkomstig van de lineare q-last, deze is:

$$
\begin{align*}
V = 0.5 \cdot 9 \cdot 1 = 4.5 \rm{kN}
\end{align*}
$$

Voor het torsie moment kijken we naar het linear verdeelde moment, deze is:

$$
\begin{align*}
M_t = 0.5 \cdot 7 \cdot 4.5 = 15.75 \rm{kNm}
\end{align*}
$$
::::

:::::{exercise}

Bepaal de doorsnedegrootheden

```{h5p} https://tudelft.h5p.com/content/1292808814792328207/embed
```

:::::

% solution_start

::::{uitwerking}

Doordat de doorsnede symmetrisch is in het x, z vlak ligt het dwarskrachtencentrum op deze as. Dus $\bar{y} = 0$.

Voor $\bar{z}$ t.o.v. de bovenzijde komen we op het volgende uit:

$$
\begin{align*}
\bar{z} = \frac{(420 \cdot 11) \cdot 0 + 2 \cdot (200 \cdot 11) \cdot 100}{420 \cdot 11 + 2 \cdot (200 \cdot 11)} = \frac{2000}{41} = 48.78 \rm{mm}
\end{align*}
$$

```{figure} lesoefening2_data/NC.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```

Nu kunnen we de traagheidsmomenten berekenen. Het traagheidsmoment van deze doorsnede wordt gegeven door:

$$
\begin{align*}
I_{zz} &= \sum_{i} \cfrac{b_i \, h_i^3}{12} + b_i \cdot h_i \cdot z_{i \, tot \, N.C.}\\
&= 420 \cdot 11 \cdot 48.78^2 + 2 \cdot \frac{11 \cdot 200^3}{12} + 2 \cdot 11 \cdot 200 \cdot (151.22 - 100)^2\\
&= 37.2 \cdot 10^6 \, \rm{mm^4}
\end{align*}
$$

Voor het torsie traagheids moment gebruiken we de volgende formule:

$$
\begin{align*}
I_{t} &= \sum\limits_{i}{\frac{1}{3} \cdot h_i \cdot t_i^3} \\
&= 2 \cdot \frac{1}{3} \cdot 200 \cdot 11^3 + \frac{1}{3} \cdot 420 \cdot 11^3 \\
&= 36.4 \cdot 10^4 \, \rm{mm^4}
\end{align*}
$$


:::::

:::::{exercise}

Bepaal de spanningen daar waar de totale schuifspanning maximaal is.

```{h5p} https://tudelft.h5p.com/content/1292808816765398657/embed
```

:::::

:::{uitwerking}

Als eerste moeten we het afschuivende deel bepalen waar de schuifspanning dus maximaal is, dit is ten hoogte van het normaalkrachtencentrum. Het afschuivende deel wordt dan:

$$
\begin{align*}
S_{z} &= A_{\rm{afschuivend} \, \rm{deel}} \, z_{\rm{N.C.} \longleftrightarrow \rm{zwaartepunt} \, \rm{afschuivend} \, \rm{deel} } \\
&=  2 \cdot \left(11 \cdot 151.22\right) \cdot \left(151.22 -\cfrac{151.22}{2}\right)\\
&= 251542.4 \, \rm{mm^3}
\end{align*}
$$

De absolute waarde van de schuifspanning t.g.v. de kromming is:

$$
\begin{align*}
\left| \tau_{\rm{t.g.v. \, kromming}} \right| &= \cfrac{\left|V_{z} \, S_{z}^{\rm{a}}\right|}{b \, I_{zz}} \\
&= \cfrac{\left| 4500 \, \cdot 25.2 \cdot 10^4 \right|}{2 \cdot 11 \cdot 37.2 \cdot 10^6} \\
&= 1.38 \, \rm{MPa}
\end{align*}
$$

Aangezien de dwarskracht naar beneden wijst in de negatieve snede is de richting van de schuifspanning ook naar beneden. 


Als volgende gaan we de schuifspanning berekenen ten gevolgen van torsie. Deze is maximaal als $e_{m}$ maximaal is aangezien de andere factoren constant zijn in onderstaande formule.

$$
\tau \left(e_{\rm{m}}\right) = \cfrac{M_t \cdot e_{\rm{m}}}{\frac{1}{2} \cdot I_{\rm{t}}}
$$

$e_m$ is overal hetzelfde, namelijk de halve dikte. Dit geeft dan voor het torsie traagheidsmoment:

$$
\begin{align*}
\tau &= \frac{16.75 \cdot 10^6 \cdot \frac{11}{2}}{\frac{1}{2} \cdot 36.4 \cdot 10^4} \\
&= 476.2 \, \rm{MPa}
\end{align*}
$$

En daar waar de schuifspanningen maximaal zijn daar zijn de spanningen 0 dus $\sigma = 0$

:::

:::::{exercise}

Waar zijn de schuifspanningen maximaal voor een negatieve doorsnde?

```{figure} ./lesoefening2_data/opties.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/torsion_stress
```

```{h5p} https://tudelft.h5p.com/content/1292808826295748657/embed
```

:::::
