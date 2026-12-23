# Voorbeeld

Het bepalen van het dwarskrachtencentrum wordt getoond in het volgende voorbeeld.

::::::{example}

Gegevens is de volgende constructie en doorsnede:

::::{grid-center} 2 2 2 2

:::{grid-item}
:columns: auto

```{figure} ./instructie_data/constructie.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
:::

:::{grid-item}
:columns: auto

```{figure} ./instructie_data/doorsnede.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
:::

::::

De doorsnede is symmetrisch in de $y$-richting, maar niet in de $z$-richting. We weten daarmee dat het dwarskrachtencentrum op de verticale symmetrieas ligt:

```{figure} ./instructie_data/voorbeeld_symmetrie.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

Om de ligging op de symmetrieas te bepalen moeten we de schuifspanningen ten gevolge van kromming in de $y$-richting bepalen. De grootte van de kromming is niet relevant omdat we enkel de werklijn van de resultante zoeken. In ons schuifspanningsmodel kunnen we dus een willekeurige waarde kiezen voor de dwarskracht in de $y$-richting. We kiezen hiervoor een waarde van $128 \, \rm{kN}$, enkel omdat deze waarde op mooie gehele waardes uitkomt. Over het algemeen weet je dat niet bij een berekening.

Als we een dwarskracht in de $y$-richting op deze doorsnede aannemen kunnen we zonder een berekening te maken al het volgende zeggen over de schuifspanningen in de verschillende delen van de doorsnede:

- Op de vrije uiteindes van de flens is de schuifspanning gelijk aan 0
- De verticale flens zal een lineair verloop van de schuifspanning hebben in de verticale richting.
- Het horizontale lijf zal een parabolisch verloop van de schuifspanning hebben in de horizontale richting.
- Het maximum van de schuifspanning zit ter breedte van het normaalkrachtencentrum die op de symmetrieas ligt omdat daar het statisch moment van het afschuivend gedeelte het grootst is.
- Vanwege de stroming van de schuifstroom zal de schuifspanning vanuit de vrije uiteindes naar het lijf stromen, daar samenvoegen en in de andere flenzen weer splitsen en naar de vrije uiteindes stromen.

```{figure} ./instructie_data/voorbeeld_verloop.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

Om de daadwerkelijke waardes te berekenen hebben we in ieder geval het traagheidsmoment $I_{yy}$ nodig. De hoogte van het zwaartepunt in de $z$-richting hebben we daarvoor niet nodig.

$$
\begin{align*}
I_{yy} = & 2 \cdot \left(\underbrace{\cfrac{1}{12}\cdot \left(160+40\right)\cdot 8^3}_{\rm{wordt}   \, \rm{verwaarloosd}} +\left(40+160\right) \cdot 8 \cdot  200^2 \right)\ \\
& + \cfrac{1}{12}\cdot 8 \cdot 400^3\\
\approx & 170.\bar{6} \cdot 10^6 \, \rm{mm^4}
\end{align*}
$$

Uit het eerder bepaalde verloop blijkt dat een aantal punten interessant zijn om de schuifspanning te bepalen:

- Ter breedte van het normaalkrachtencentrum
- Rondom de aansluiting van het lijf met de flens

Beginnend met de schuifspanning op het afschuifvlak net boven de aansluiting van het lijf met de flens:

```{figure} ./instructie_data/S1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

$$
\begin{align*}
S_{y}^{\rm{a}} &= 8 \cdot 40 \cdot \left(-200\right) = -64000 \, \rm{mm^3} \\
\tau &\approx \cfrac{\left| 128000 \cdot \left(-64000\right)\right|}{8 \cdot  170.\bar{6} \cdot 10^6 } \approx 6 \, \rm{MPa}
\end{align*}
$$

Vervolgens de schuifspanning op het afschuifvlak net onder de aansluiting van het lijf met de flens:

```{figure} ./instructie_data/S2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

$$
\begin{align*}
S_{y}^{\rm{a}} &= 8 \cdot 160 \cdot \left(-200\right) = -256000 \, \rm{mm^3} \\
\tau &\approx \cfrac{\left| 128000 \cdot \left(-256000\right)\right|}{8 \cdot  170.\bar{6} \cdot 10^6 } \approx 24 \, \rm{MPa}
\end{align*}
$$

Vervolgens de schuifspanning op het afschuifvlak net links van de aansluiting van het lijf met de flens:

```{figure} ./instructie_data/S3.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

$$
\begin{align*}
S_{y}^{\rm{a}} &= -64000 + \left(-256000\right) = -320000 \, \rm{mm^3} \\
\tau &\approx \cfrac{\left| 128000 \cdot \left(-320000\right)\right|}{8 \cdot  170.\bar{6} \cdot 10^6 } \approx 30 \, \rm{MPa}
\end{align*}
$$

En tot slot de schuifspanning op het afschuifvlak ter breedte van het normaalkrachtencentrum:

```{figure} ./instructie_data/S4.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

$$
\begin{align*}
S_{y}^{\rm{a}} &= -320000 + 8 \cdot 200 \cdot \left(-100\right) = -480000 \, \rm{mm^3} \\
\tau &\approx \cfrac{\left| 128000 \cdot \left(-480000\right)\right|}{8 \cdot  170.\bar{6} \cdot 10^6 } \approx 45 \, \rm{MPa}
\end{align*}
$$

Dit geeft het volgende schuifspanningsverloop:

```{figure} ./instructie_data/conclusie.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

Om de locatie van het dwarskrachtencentrum te bepalen moeten we nu de werklijn van de resultante van deze schuifspanningen bepalen. Daarvoor kunnen we eerst de resultante kracht op elk deel van de doorsnede bepalen:

```{figure} ./instructie_data/resultantes.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

Beginnend met $F_1$, de kracht op het bovenste deel van de flens is:

$$
F_1 \approx \frac{1}{2} \cdot 8 \cdot 40 \cdot 6 \approx 960 \, \rm{N}
$$

Vervolgens $F_2$, de kracht op het onderste deel van de flens is:

$$
F_2 \approx \frac{1}{2} \cdot 8 \cdot 160 \cdot 24 \approx 15360 \, \rm{N}
$$

Vervolgens $F_3$, de kracht op het linker deel van het lijf is. Deze kan bepaald worden door de schuifspanningsverdeling op te delen in een rechthoek en parabolisch deel:

```{figure} ./instructie_data/parabool.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

$$
F_3 \approx 8 \cdot 400 \cdot 30 + \frac{2}{3} \cdot 8 \cdot 400 \cdot \left(45-30\right) \approx 128000 \, \rm{N}
$$

:::::{note}
Deze waarde had je ook kunnen vinden door gelijk te stellen aan de totale dwarskracht van $128 \, \rm{kN}$: het lijf draagt immers de volledige dwarskracht in $y$-richting.
:::::

Vervolgens kan de werklijn van de resultante gevonden worden. De totale kracht is $128 \, \rm{kN}$ in horizontale richting en $0 \, \rm{N}$ in verticale richting. De werklijn kan daarmee gevonden worden:

```{figure} ./instructie_data/werklijn_onb.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

$$
\begin{align*}
\left. \sum T \right| _{\rm{lijf}}^{\rm{spanningen}} &= \left. \sum T \right| _{\rm{lijf}}^{128 \, \rm{kN}}\\
-128 \cdot z_{\rm{D.C.}} &= 0.96 \cdot 200 + 0.96 \cdot 200 - 15.36 \cdot 200 - 15.36 \cdot 200 \\
z_{\rm{D.C.}} &= 45 \, \rm{mm}
\end{align*}
$$

Dus de horizontale werklijn van de resultante van de schuifspanningen grijpt $45 \, \rm{mm}$ boven het lijf aan:

```{figure} ./instructie_data/werklijn_bek.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

Daarmee kan de locatie van het dwarskrachtencentrum worden bepaald door het snijpunt van deze werklijn met de symmetrieas te bepalen:

```{figure} ./instructie_data/DC_oplossing.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

::::::

```{hide-sticky-margin}
```