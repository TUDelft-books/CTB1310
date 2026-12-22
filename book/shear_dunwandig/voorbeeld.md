
# Voorbeeld

Gegeven is de volgende constructie en doorsnede:

::::{grid-center} 2

:::{grid-item}
:columns: auto

```{figure-start} ./instructie_data/constructie.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

```{figure-end}
```

:::

:::{grid-item}
:columns: auto

```{figure-start} ./instructie_data/doorsnede.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

Dunwandige, positieve doorsnede

```{figure-end}
```

:::

::::

Gevraagd is het volledige schuifspanningsverloop in de doorsnede.

::::::::::{steps}
:::::::::{step} Bepaal de vorm van het schuifspanningsprofiel

Zonder een berekening te maken kunnen we al wat zeggen over de schuifspanningen in de verschillende delen van de doorsnede:

:::::::{card-carousel} 1

::::::{card}

```{figure} ./instructie_data/verloop_1_1.svg
:name: verloop_1_1
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

Vanwege symmetrie moet de schuifspanning middenin de flens gelijk zijn aan $0$ en moet het schuifspanningsprofiel links van de $z$-as gespiegeld zijn aan het profiel rechts van de $z$-as.

```{card-navigation}
:next: verloop_1_2
```

::::::
::::::{card}

```{figure} ./instructie_data/verloop_1_2.svg
:name: verloop_1_2
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```
Dat geldt ook voor de vrije uiteindes van zowel de flens als het lijf.

```{card-navigation}
:previous: verloop_1_1
:next: verloop_1_3
```

::::::

::::::{card}

```{figure} ./instructie_data/verloop_1_3.svg
:name: verloop_1_3
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

De horizontale flens zal een lineair verloop van de schuifspanning hebben in de horizontale richting.

```{card-navigation}
:previous: verloop_1_2
:next: verloop_1_4
```
::::::

::::::{card}

```{figure} ./instructie_data/verloop_1_4.svg
:name: verloop_1_4
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```
Het verticale lijf zal een parabolisch verloop van de schuifspanning hebben in de verticale richting.

```{card-navigation}
:previous: verloop_1_3
:next: verloop_1_5
```

::::::

::::::{card}

```{figure} ./instructie_data/verloop_1_5.svg
:name: verloop_1_5
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

Het maximum van de schuifspanning zit ter hoogte van het normaalkrachtencentrum omdat daar het statisch moment van het afschuivend gedeelte het grootst is.

```{card-navigation}
:previous: verloop_1_4
:next: verloop_1_6
```
::::::

::::::{card}

```{figure} ./instructie_data/verloop_1_6.svg
:name: verloop_1_6
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

De karakteristieke punten van het schuifspanningsprofiel zijn dus het ter hoogte van het normaalkrachtencentrum en rondom de aansluiting van het lijf met de flens.

```{card-navigation}
:previous: verloop_1_5
```
::::::
:::::::
:::::::::
:::::::::{step} Bepaal de schuifspanning op een aantal karakteristieke afschuivende delen.

Om de daadwerkelijke waardes te berekenen beginnen we met het bepalen van de doorsnedegrootheden, startend met het oppervlakte $A$.

$$
A = 200 \cdot 4 + 2 \cdot 4 \cdot 150 = 2000 \, \rm{mm^2}
$$

Vervolgens kunnen we het zwaartepunt/normaalkrachtencentrum bepalen.

$$
\bar{z}_{\rm{N.C.}} = \cfrac{2 \cdot 150 \cdot 4 \cdot \cfrac{150}{2}}{2000} = 45 \, \rm{mm}
$$

Daarmee kan het traagheidsmoment $I_{zz}$ worden bepaald.

$$
\begin{align*}
I_{zz} = &  \,\cfrac{1}{12} \cdot 200 \cdot 4^3 + 200 \cdot 4\ \cdot \left(-45\right)^2 \\
& + 2 \cdot \left( \cfrac{1}{12} \cdot 4 \cdot 150^3 + 4 \cdot 150 \cdot 
\left( \cfrac{150}{2} -45 \right)^2 \right)\\
\approx & \, 4.95 \cdot 10^6 \, \rm{mm^4}
\end{align*}
$$

De dwarskracht in doorsnede $\rm{A}$ is $V_z = 9.9 \, \rm{kN} \, \left(\negativeshear\right)$.

Vervolgens kunnen we de schuifspanningen berekenen:

:::::{tab-set}
::::{tab-item} Ter hoogte van N.C.
Beginnend met de schuifspanning ter hoogte van het normaalkrachtencentrum, waarbij één van de twee lijven wordt doorgesneden:

```{figure} ./instructie_data/snede1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```


$$
\begin{align*}
S_{z}^{\rm{a}} &= 4 \cdot \left(150 - 45 \right) \cdot \cfrac{\left(150 - 45 \right)}{2} = 22050 \, \rm{mm^3} \\
\tau &= \cfrac{\left| V \, S_{z}^{\rm{a}} \right| }{I_{zz} \, t} \approx \cfrac{\left| 9900 \cdot 22050\right|}{4 \cdot  4.95 \cdot 10^6 } \approx 11 \, \rm{MPa}
\end{align*}
$$

::::
::::{tab-item} Net onder het knooppunt
Vervolgens net onder de aansluiting van het lijf met de flens, waarbij wederom één van de twee lijven wordt doorgesneden:

```{figure} ./instructie_data/snede2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

$$
\begin{align*}
S_{z}^{\rm{a}} &= 4 \cdot 150 \cdot \left(\cfrac{150}{2}-45\right) = 18000 \, \rm{mm^3} \\
\tau &= \cfrac{\left| V \, S_{z}^{\rm{a}} \right| }{I_{zz} \, t} \approx \cfrac{\left| 9900 \cdot 18000\right|}{4 \cdot  4.95 \cdot 10^6 } \approx 9.0 \, \rm{MPa}
\end{align*}
$$

::::
::::{tab-item} Net links van het knooppunt
Vervolgens nemen we een afschuifvlak net links van de linker aansluiting van het lijf met de flens, waarbij nu de flens wordt doorgesneden:

```{figure} ./instructie_data/snede3.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

$$
\begin{align*}
S_{z}^{\rm{a}} &= 4 \cdot 50 \cdot \left(-45\right) = -9000 \, \rm{mm^3} \\
\tau &= \cfrac{\left| V \, S_{z}^{\rm{a}} \right| }{I_{zz} \, t} \approx \cfrac{\left| 9900 \cdot -9000\right|}{4 \cdot  4.95 \cdot 10^6 } \approx 4.5 \, \rm{MPa}
\end{align*}
$$
::::
::::{tab-item} Net rechts van het knooppunt

En tot slot het afschuifvlak net rechts van de linker aansluiting van het lijf met de flens, wederom met de flens doorgesneden:

```{figure} ./instructie_data/snede4.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

Het statisch moment kan worden berekend door het statisch moment van net onder het knooppunt en net links van het knooppunt bij elkaar op te tellen:

$$
\begin{align*}
S_{z}^{\rm{a}} &= 18000-9000 = 9000 \, \rm{mm^3} \\
\tau &= \cfrac{\left| V \, S_{z}^{\rm{a}} \right| }{I_{zz} \, t} \approx \cfrac{\left| 9900 \cdot 9000\right|}{4 \cdot  4.95 \cdot 10^6 } \approx 4.5 \, \rm{MPa}
\end{align*}
$$
::::
:::::

Dit geeft dus het volgende schuifspanningsverloop:

```{figure} ./instructie_data/conclusie.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::::::::

:::::::::{step} Leid het teken van de schuifspanningen af aan de hand van de richting van de snedekracht.

Als we de stroming van de schuifspanningen in de doorsnede tekenen zijn er twee opties:

::::{grid-center}
:::{grid-item-card} Resultante van de schuifspanningen loopt omhoog

```{figure} ./instructie_data/optie_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```
:::

:::{grid-item-card} Resultante van de schuifspanningen loopt omlaag

```{figure} ./instructie_data/optie_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::
::::

Op deze positieve doorsnede werkt de dwarskracht omlaag, dus is dit het uiteindelijke schuifspanningsprofiel:

```{figure} ./instructie_data/conclusie_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::::::::
::::::::::

```{hide-sticky-margin}
```