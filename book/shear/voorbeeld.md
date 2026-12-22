# Voorbeeld

Het bepalen van de schuifspanningen voor een niet-rechthoekige doorsnede wordt getoond op onderstaande voorbeeld.

:::::{grid-center}

::::{grid-item}
:columns: auto

```{figure-start} ./instructie_data/voorbeeld_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
:figclass: sticky-margin
```
Positieve doorsnede bij $\rm{A}$
```{figure-end}
```
::::

::::{grid-item}
:columns: auto

```{figure} ./instructie_data/voorbeeld_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
:figclass: sticky-margin
```
::::
:::::

::::::::::{steps}
:::::::::{step} Bepaal de vorm van het schuifspanningsprofiel

Slechts in een deel van de doorsnede kunnen we de schuifspanningen bepalen. Als we kijken naar welke afschuifvlakken mogelijk zijn moeten rekening houden met dat deze afschuifvlakken moeten loodrecht op de randen worden genomen. Daarnaast mag het afschuifvlak niet genomen worden in de buurt van een overgang in breedte:

:::::{grid-center}

::::{grid-item-card} Onjuiste afschuifvlakken
:columns: auto
```{figure} ./instructie_data/mogelijke_afschuifvlakken_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```
::::

::::{grid-item-card} Geldige afschuifvlakken.
:columns: auto

```{figure} ./instructie_data/mogelijke_afschuifvlakken_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```
::::
:::::

Daarmee kunnen we alleen de schuifspanning bepalen in het diagonale gedeelte en is het verloop verder onbekend.

:::::::::

:::::::::{step} Bepaal de schuifspanning op een aantal karakteristieke afschuivende delen

We kunnen beginnen met de dwarskracht in $\rm{A}$: $V_z = 120 \, \rm{kN} \, \left(\positiveshear\right)$.

We kunnen de schuifspanningen dus alleen bepalen in het diagonale gedeelte en dan niet te dicht bij de hoeken. Er wordt gekozen voor een afschuifvlak op een vrij willekeurige hoogte van $\bar{z} = -48 \, \rm{mm}$.

```{figure} ./instructie_data/snede.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```


Nu moeten we eerst de doorsnedegrootheden worden bepaald, beginnend met het oppervlakte $A$.

```{figure} ./instructie_data/A.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

$$
A = 280 \cdot 140 \cdot \cfrac{1}{2} - 200 \cdot 100 \cdot \cfrac{1}{2} = 9600 \, \rm{mm^2}
$$

Vervolgens kunnen we het zwaartepunt/normaalkrachtencentrum bepalen. Daarvoor verdelen we de constructie in parallellogrammen en driehoeken, elk met een eigen zwaartepunt ($\rm{C}$)

```{figure} ./instructie_data/statisch_moment.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

$$
\bar{z}_{\rm{N.C.}} = \cfrac{40 \cdot 100 \cdot -50 \cdot 2 + 80 \cdot 40 \cdot \cfrac{1}{2} \cdot \left(-100 - \cfrac{1}{3} \cdot 40 \right)}{9600} = 60.\bar{5} \, \rm{mm}
$$

Daarmee kan het traagheidsmoment $I_{zz}$ worden bepaald, gebruik makend van dezelfde onderverdeling als voor het zwaartepunt.

$$
\begin{align*}
I_{zz} = &  \,2 \cdot \left( \cfrac{1}{12} \cdot 40 \cdot 100^3 + 100 \cdot 40\ \cdot \left(60.\bar{5} - 50 \right)^2 \right) \\
& + \cfrac{1}{36} \cdot 80 \cdot 40^3 + 80 \cdot 40 \cdot \cfrac{1}{2} \cdot \left(60.\bar{5} - \left(100 + \cfrac{1}{3} \cdot 40 \right) \right)^2 \\
\approx & \, 12.2 \cdot 10^6 \, \rm{mm^4}
\end{align*}
$$

Nu kan het statisch moment van het afschuivend deel worden bepaald. Dit afschuivend deel is verdeeld in een gekantelde rechthoek en driehoek, waarvan de afmetingen volgen uit de goniometrie van de doorsnede. In onderstaande figuur is het afschuivend deel met afmetingen getoond, met de $\rm{N.C.}$ van de hele doorsnede op $60.\bar{5} \, \rm{mm}$ vanaf de onderkant en het snijpunt van afschuifvlak en hartlijn op $-48 \, \rm{mm}$


```{figure} ./instructie_data/Sa.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

$$
\begin{align*}
S_{z}^{\rm{a}} = & \, 40 \cdot 20 \cdot \cfrac{1}{2} \cdot \left(60.\bar{5} - \cfrac{20}{3} \right)\\
& + 20 \sqrt{2} \cdot 38 \sqrt{2} \cdot \left(60.\bar{5} - \cfrac{58}{2} \right) \\
= & \, 69520 \, \rm{mm}^3
\end{align*}
$$

Dit geeft:

$$
\tau = \cfrac{\left| V_z \, S_{z}^{\rm{a}} \right| }{I_{zz} \, t} \approx \cfrac{\left| 120000 \cdot 69520\right|}{12.2 \cdot 10^6 \cdot 20 \sqrt{2}} \approx 25.4 \, \rm{MPa}
$$

Het resultaat is dus een evenredig verdeelde schuifspanning op ons schuifvlak. De werklijn is dwars op het afschuifvlak en evenwijdig aan de rand en de richting is nog niet bepaald:


```{figure} ./instructie_data/resultaat.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::::::::

:::::::::{step} Leid het teken van de schuifspanningen af aan de hand van de richting van de snedekracht.

We hebben een positieve doorsnede en het vervormingsteken was $\positiveshear$. Daarmee werkt de dwarskracht dus omhoog, en moet de resultante van de schuifspanning ook omhoog lopen. Vanwege symmetrie moet dat zowel in het linker als rechter gedeelte omhoog lopen. Daarmee is de richting van de schuifspanningen bepaald:

```{figure} ./instructie_data/resultaat_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::::::::
:::::::::{step} Teken het schuifspanningsprofiel in het 2D.

Omdat het voor deze doorsnede niet mogelijk is om overal het schuifspanningsmodel toe te passen, kunnen we ook niet het volledige schuifspanningsprofiel in de doorsnede tekenen.

:::::::::
::::::::::

```{hide-sticky-margin}
```
