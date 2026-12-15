# Voorbeeld

Het bepalen van de schuifspanningen voor een niet-rechthoekige doorsnede wordt getoond op onderstaande voorbeeld.

```{figure} ./instructie_data/voorbeeld.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

Gevraagd is de absolute waarde van schuifspanningen ergens op een positieve doorsnede bij $\rm{A}$.

Allereerst kunnen we de afschuifvlakken bepalen waar we de schuifspanningen kunnen berekenen. Deze afschuifvlakken moeten loodrecht op de randen worden genomen. Daarnaast mag het afschuifvlak niet genomen worden in de buurt van een overgang in breedte. Dat heeft tot gevolg dat de afschuifvlakken alleen in de getoonde delen kunnen worden genomen. Links zijn afschuifvlakken getoond die niet mogelijk zijn, rechts mogelijke afschuifvlakken.

```{figure} ./instructie_data/mogelijke_afschuifvlakken.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

We kunnen de schuifspanningen dus alleen bepalen in het diagonale gedeelte en dan niet te dicht bij de hoeken. We kiezen daarom voor een afschuifvlak op een vrij willekeurige hoogte van $\bar{z} = -48 \, \rm{mm}$.

```{figure} ./instructie_data/snede.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

Nu moeten we eerst de doorsnedegrootheden worden bepaald, beginnend met het oppervlakte $A$.

```{figure} ./instructie_data/A.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

$$
A = 280 \cdot 140 \cdot \cfrac{1}{2} - 200 \cdot 100 \cfrac{1}{2} = 9600 \, \rm{mm^2}
$$

Vervolgens kunnen we het zwaartepunt/normaalkrachtencentrum bepalen. Daarvoor verdelen we de constructie in parallellogrammen en driehoeken, elk met een eigen zwaartepunt ($\rm{C}$)

```{figure} ./instructie_data/statisch_moment.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

$$
\bar{z}_{\rm{N.C.}} = \cfrac{40 \cdot 100 \cdot 50 \cdot 2 + 80 \cdot 40 \cdot \cfrac{1}{2} \cdot \left(100 + \cfrac{1}{3} \cdot 40 \right)}{9600} = 60.\bar{5} \, \rm{mm}
$$

Daarmee kan het traagheidsmoment $I_{zz}$ worden bepaald, gebruik makend van dezelfde onderverdeling als voor het zwaartepunt.

$$
\begin{align*}
I_{zz} = &  \,2 \cdot \left( \cfrac{1}{12} \cdot 40 \cdot 100^3 + 100 \cdot 40\ \cdot \left(60.\bar{5} - 50 \right)^2 \right) \\
& + \cfrac{1}{36} \cdot 80 \cdot 40^3 + 80 \cdot 40 \cdot \cfrac{1}{2} \cdot \left(60.\bar{5} - \left(100 + \cfrac{1}{3} \cdot 40 \right) \right)^2 \\
\approx & \, 12.2 \cdot 10^6 \, \rm{mm^4}
\end{align*}
$$

Nu kan het statisch moment van het afschuivend deel worden bepaald. We kiezen voor een afschuifvlak met de hartlijn op $\bar{z} = -48 \, \rm{mm}$. Het afschuivend deel nemen we het deel onder deze snede, hoewel we ook het andere deel hadden kunnen nemen, maar dat is complexer. Dit afschuivend deel is verdeeld in een gekantelde rechthoek en driehoek, waarvan de afmetingen volgen uit de goniometrie van de doorsnede. In onderstaande figuur is het afschuivend deel met afmetingen getoond, met de $\rm{N.C.}$ van de hele doorsnede op $60.\bar{5} \, \rm{mm}$ vanaf de onderkant en het snijpunt van afschuifvlak en hartlijn op $-48 \, \rm{mm}$


```{figure} ./instructie_data/Sa.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

$$
\begin{align*}
S_{z}^{\rm{a}} = & \, 40 \cdot 20 \cdot \cfrac{1}{2} \cdot \left(60.\bar{5} - \cfrac{20}{3} \right)\\
& + 20 \sqrt{2} \cdot 38 \sqrt{2} \cdot \left(60.\bar{5} - \cfrac{38}{2} \right) \\
= & \, 84720 \, \rm{mm}^3
\end{align*}
$$

Dit geeft:

$$
\tau = \cfrac{\left| V_z \, S_{z}^{\rm{a}} \right| }{I_{zz} \, t} \approx \cfrac{\left| 120000 \cdot 84720\right|}{12.2 \cdot 10^6 \cdot 20 \sqrt{2}} \approx 29.6 \, \rm{MPa}
$$

Het resultaat is dus een evenredig verdeelde schuifspanning op ons schuifvlak. De werklijn is dwars op het afschuifvlak en evenwijdig aan de rand en de richting is nog niet bepaald. Het bepalen van de richting passen we pas een volgende keer toe bij dunwandige doorsneden. In onderstaande figuur is deze schuifspaning getoond.


```{figure} ./instructie_data/resultaat.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```


```{hide-sticky-margin}
```