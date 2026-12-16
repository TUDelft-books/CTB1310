# Begeleide oefening 2

Gegeven is de volgende doorsnede:

```{figure} ./lesoefening2_data/voorbeeld.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
```

Verder is gegeven dat voor een segment van een ring geldt:

```{figure-start} ./lesoefening2_data/Centroid_of_an_annular_sector.svg.png
:name: cirkelsegment
:source: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Centroid_of_an_annular_sector.svg)
:author: DuckRabbitDuckRabbit
:license: CC-BY-SA
:copyright: © DuckRabbitDuckRabbit 2020
:date: 2020-12-13
:placement: caption
:width: 30%

Zwaartepunt $\bar{x}$ van een ringsegment met binnenste straal $r_1$, buitenste straal $r_2$ en totale hoek $2\alpha$.
```

$$
\begin{align*}
A &= \alpha \left( r_2^2 - r_1^2 \right) \\
\bar{x} &= \cfrac{2 \sin \left( \alpha \right)}{ 3 \alpha} \cfrac{r_2^3 - r_1^3}{r_2^2 - r_1^2}
\end{align*}
$$

```{figure-end}
```

:::::{exercise}

Gegeven zijn een aantal mogelijke punten waarop de schuifspanning kan worden bepaald:

```{figure} ./lesoefening2_data/punten.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
```

Je mag er vanuit gaan dat $R \gg b$ voor alle relevante afschuifvlakken.

<!-- Converted from https://tudelft.h5p.com/content/1292778320901018827/embed; review before publishing. -->
```{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1


Kan je met ons schuifspanningsmodel de schuifspanning in punt 1 bepalen?

---
[x] Ja, want het voldoet aan alle aannames
[ ] Ja, zowel de richting als waarde zijn te bepalen vanwege symmetrie
[ ] Alleen de richting is te bepalen vanwege symmetrie
[ ] Nee, want er is een overgang in breedte
[ ] Nee, want er is geen vlak afschuifvlak mogelijk die loodrecht op de randen staat
[ ] Nee, want de constructie is niet symmetrisch
[ ] Nee, want de constructie is inhomogeen
---
```

```{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1


Kan je met ons schuifspanningsmodel de schuifspanning in punt 2 bepalen?

---
[x] Ja, want het voldoet aan alle aannames
[ ] Ja, zowel de richting als waarde zijn te bepalen vanwege symmetrie
[ ] Alleen de richting is te bepalen vanwege symmetrie
[ ] Nee, want er is een overgang in breedte
[ ] Nee, want er is geen vlak afschuifvlak mogelijk die loodrecht op de randen staat
[ ] Nee, want de constructie is niet symmetrisch
[ ] Nee, want de constructie is inhomogeen
---
```

```{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1


Kan je met ons schuifspanningsmodel de schuifspanning in punt 3 bepalen?

---
[x] Ja, want het voldoet aan alle aannames
[ ] Ja, zowel de richting als waarde zijn te bepalen vanwege symmetrie
[ ] Alleen de richting is te bepalen vanwege symmetrie
[ ] Nee, want er is een overgang in breedte
[ ] Nee, want er is geen vlak afschuifvlak mogelijk die loodrecht op de randen staat
[ ] Nee, want de constructie is niet symmetrisch
[ ] Nee, want de constructie is inhomogeen
---
```

```{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1


Kan je met ons schuifspanningsmodel de schuifspanning in punt 4 bepalen?

---
[x] Ja, want het voldoet aan alle aannames
[ ] Ja, zowel de richting als waarde zijn te bepalen vanwege symmetrie
[ ] Alleen de richting is te bepalen vanwege symmetrie
[ ] Nee, want er is een overgang in breedte
[ ] Nee, want er is geen vlak afschuifvlak mogelijk die loodrecht op de randen staat
[ ] Nee, want de constructie is niet symmetrisch
[ ] Nee, want de constructie is inhomogeen
---
```

```{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1


Kan je met ons schuifspanningsmodel de schuifspanning in punt 5 bepalen?

---
[x] Ja, want het voldoet aan alle aannames
[ ] Ja, zowel de richting als waarde zijn te bepalen vanwege symmetrie
[ ] Alleen de richting is te bepalen vanwege symmetrie
[ ] Nee, want er is een overgang in breedte
[ ] Nee, want er is geen vlak afschuifvlak mogelijk die loodrecht op de randen staat
[ ] Nee, want de constructie is niet symmetrisch
[ ] Nee, want de constructie is inhomogeen
---
```

:::::

:::::{exercise}

Gegeven zijn vier mogelijke schuifspanningsverdelingen.

```{figure} ./lesoefening2_data/verloop.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
```

<!-- Converted from https://tudelft.h5p.com/content/1292778326294019037/embed; review before publishing. -->
```{question-multiple-choice-inline}
:variant: multiple-select
:columns: 2


Welk schuifspanningsverloop kan juist zijn?

---
[x] Optie 1
[ ] Optie 2
> Dit schuifspanningsverloop hoort bij wringing, wat later in dit vak nog behandeld zou worden.
[ ] Optie 3
> Bij een symmetrisch afschuivend deel moet het statisch moment wel 0 zijn in de verticale snedes en toenemen tot de maximale waarde voor een horizontale snede.

Daarnaast is de schuifspanning in dit geval niet evenredig verdeeld over de afschuifvlakken
[ ] Optie 4
> In dit geval zijn er allerlei schuifspanningen op vrije randen.
---
```

:::::

:::::{exercise}

Bepaal de doorsnedegrootheden

<!-- Converted from https://tudelft.h5p.com/content/1292778334042905987/embed; review before publishing. -->
```{question-short-answer-inline}
:variant: gaps


Check je resultaten. Rond af op gehele getallen

---
MRPE[67500\cdot \pi;0.0025;6]
MRP[60;0.0025]
^^^
?
$A =$ {gap} $\cdot \pi \, \rm{mm}^2$

$I_{\rm{zz}} = $ {gap} $\rm{dm}^4$
---
```

:::::

% solution_start

::::{uitwerking}

Voor de oppervlakte van de dikwandige ring geldt de volgende formule:

$$
\begin{align*}
A &= \alpha \left( r_2^2 - r_1^2 \right) \\
&= \pi \cdot \left(300^2 - 150^2\right) \\
&= 67500 \pi \, \rm{mm^2}
\end{align*}
$$

Voor het berekenen van het traagheidsmoment van de dikwandige ring geldt het volgende:

$$
\begin{align*}
I &= \cfrac{\pi}{4} \left(r_2^4 - r_1^4 \right) \\
&= \cfrac{\pi}{4} \left(300^4 - 150^4 \right) \\
&= 60 \, \rm{dm^4}
\end{align*}
$$

::::

% solution_end

:::::{exercise}

Stel je wilt de formule getoond in {numref}`cirkelsegment` zelf afleiden in het $y,z$-assenstelsel van de doorsnede.

::::{hint}

Voorbeeld van een hoek van $-\cfrac{\pi}{4}$.

```{figure} ./lesoefening2_data/voorbeeld_hoek.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
```

::::

<!-- Converted from https://tudelft.h5p.com/content/1292808037756808497/embed; review before publishing. -->
```{question-multiple-choice-inline}
:variant: single-select
:columns: 1 3 3 3


Welke van de volgende formules is/zijn correct voor de locatie van het zwaartepunt van dat afschuivende gedeelte?

---
[x] $\bar z^{\rm{a}} = \cfrac{S_z^{\rm{a}}}{A^{\rm{a}}}$
[ ] $\bar z^{\rm{a}} = \cfrac{I_{zz}^{\rm{a}}}{A^{\rm{a}}}$
[ ] $\bar z^{\rm{a}}= \cfrac{I_{zz^{\rm{a}}}}{S_{z}^{\rm{a}}}$
---
```

```{question-multiple-choice-inline}
:variant: single-select
:columns: 1 1 3 3


Welke van de volgende formules is/zijn correct voor de locatie van het zwaartepunt van dat afschuivende gedeelte?

---
[x] $\bar z^{\rm{a}} = \cfrac{\int\limits_{A^{\rm{a}}} z dA^{\rm{a}}}{\int\limits_{A^{\rm{a}}} dA^{\rm{a}}}$
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{A^{\rm{a}}} z^2 dA^{\rm{a}}}{\int\limits_{A^{\rm{a}}} z dA^{\rm{a}}}$
> $\int\limits_A z^2 dA$ is de formule voor $I_{zz}$ in plaats van $S_z$
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{A^{\rm{a}}} z^3 dA^{\rm{a}}}{\int\limits_{A^{\rm{a}}} z^2 dA^{\rm{a}}}$
> Deze formule bevat geen zinnige informatie: $\int\limits_A z^3 dA$ is geen doorsnedegrootheid.
---
```

```{question-multiple-choice-inline}
:variant: single-select
:columns: 1 2 2 2


Welke van de volgende formules is/zijn correct voor de locatie van het zwaartepunt van dat afschuivende gedeelte?

---
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} z dr d \varphi}{A^{\rm{a}}}$
> $dA$ is gelijk aan  $r dr d \varphi$. Hier ontbreekt dus de $r$
[x] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} z r dr d \varphi}{A^{\rm{a}}}$
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{- \alpha}^{+ \alpha}\int\limits_{r_1}^{r_2} z dr d \varphi}{\int\limits_A dA^{\rm{a}}}$
> $dA$ is gelijk aan  $r dr d \varphi$. Hier ontbreekt dus de $r$

Daarnaast zijn we geïnteresseerd in een symmetrisch ringsegment rondom de $z$-as, dus dat is rondom $90^{\rm{o}}$ / $\cfrac{\pi}{2}$.
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{- \alpha}^{+ \alpha}\int\limits_{r_1}^{r_2} z r dr d \varphi}{\int\limits_A dA^{\rm{a}}}$
> We zijn geïnteresseerd in een symmetrisch ringsegment rondom de $z$-as, dus dat is rondom $90^{\rm{o}}$ / $\cfrac{\pi}{2}$.
---
```

```{question-multiple-choice-inline}
:variant: single-select
:columns: 1 1 2 2


Welke van de volgende formules is/zijn correct voor de locatie van het zwaartepunt van dat afschuivende gedeelte?

---
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} r^3 \sin \left(\varphi\right) r dr d \varphi}{\int\limits_{A^{\rm{a}}} dA^{\rm{a}}}$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[x] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} r^2 \sin \left(\varphi\right) r dr d \varphi}{\int\limits_{A^{\rm{a}}} dA^{\rm{a}}}$
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} r \sin \left(\varphi\right) r dr d \varphi}{\int\limits_{A^{\rm{a}}} dA^{\rm{a}}}$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} r^3 \cos \left(\varphi\right) r dr d \varphi}{A^{\rm{a}}}$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} r^2 \cos \left(\varphi\right) r dr d \varphi}{A^{\rm{a}}}$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[ ] $\bar z^{\rm{a}} = \cfrac{\int\limits_{\frac{\pi}{2} - \alpha}^{\frac{\pi}{2} + \alpha}\int\limits_{r_1}^{r_2} r \cos \left(\varphi\right) r dr d \varphi}{A^{\rm{a}}}$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
---
```

:::::

% solution_start

::::{uitwerking}

...

::::

% solution_end

:::::{exercise}

Bepaal de maximale schuifspanning

<!-- Converted from https://tudelft.h5p.com/content/1292778356403071697/embed; review before publishing. -->
```{question-short-answer-inline}
:variant: gaps


Check je resultaten.

---
M[15.75]
M[56]
^^^
?
- $\left| S^{\rm{a}}_z \right| =$ {gap} $\rm{dm}^3$ (rond af op 2 decimalen en gebruik een . als decimaalteken)
- $\tau =$ {gap} $\rm{kPa}$ (ga uit van een positief getal voor een schuifspanning omlaag)
---
```

:::::

% solution_start

::::{uitwerking}

De maximale schuifspanning bevindt zich ter hoogte van het normaalkrachtcentrum in $\rm{z} = 0$.

Het statisch moment ter hoogte van het normaalkrachtcentrum is:

$$
\begin{align*}
S_{z}^{\rm{a}} &= A_{\rm{afschuivend} \, \rm{deel}} \, z_{\rm{N.C.} \longleftrightarrow \rm{zwaartepunt} \, \rm{afschuivend} \, \rm{deel} } \\
&= \frac{1}{2} \cdot A \cdot \cfrac{2 \cdot \sin \left( \alpha \right)}{ 3 \cdot \alpha} \cfrac{r_2^3 - r_1^3}{r_2^2 - r_1^2} \\
&= \frac{1}{2} \cdot \pi \cdot \left( r_2^2 - r_1^2 \right) \cdot \cfrac{2 \cdot \sin \left( \frac{1}{2} \cdot \pi \right)}{ \cfrac{3}{2} \pi} \cfrac{r_2^3 - r_1^3}{r_2^2 - r_1^2} \\
&= \frac{3}{2} \cdot \left(r_2^3 - r_1^3 \right) \\
&= \frac{3}{2} \cdot \left(300^3 - 150^3 \right) \\
&= 15.75 \, \rm{dm^3}
\end{align*}
$$

De dwarskracht is gegeven, deze is $2025 \pi \, \rm{kN}$.

Uiteindelijk kunnen we dan de maximale schuifspanning bepalen:

$$
\begin{align*}
\tau_{\rm{max}} &= \cfrac{V_{z} \cdot S_{z}^{\rm{a}}}{b \cdot I_{zz}} \\
&= \cfrac{2025 \pi \cdot 10^3 \, \cdot 15.75 \cdot 10^6}{\left(2 \cdot 150\right) \cdot 60 \cdot 10^8} \\
&= 56 \, \rm{MPa}
\end{align*}
$$

Omdat de dwarskracht naar beneden wijst is de schuifspanning omhoog en is deze dus negatief.

::::

% solution_end

:::::{exercise}

Waar is de schuifspanning de helft van de maximale waarde uitgedrukt als hoek van het afschuifvlak $\varphi$ tov het assenstelsel tussen $-\cfrac{\pi}{2}$ en $0$ ten opzichte van de $y$-as?

<!-- Converted from https://tudelft.h5p.com/content/1292778358149562237/embed; review before publishing. -->
```{question-short-answer-inline}
:variant: gaps


Check je resultaten. Rond af op 2 decimalen en gebruik een . als decimaalteken.

---
MRPE[-0.33\cdot \pi;0.0025;3]
^^^
?
$\varphi =$ {gap} $\rm{rad}$
---
```

:::::

% solution_start

::::{uitwerking}

We willen de hoek $\alpha$ vinden uit de formule van het statisch moment waarbij de schuifspanning precies gehalveerd is ten opzichte van de maximale schuifspanning. 

$$
\begin{align*}
\frac{1}{2} \tau_{\rm{max}} &= \cfrac{V_{z} \cdot S_{z}^{\rm{a}}}{b \cdot I_{zz}} \\
\frac{1}{2} \tau_{\rm{max}} &= \frac{V_{z}}{b \cdot I_{zz}} \cdot \alpha \cdot \left( r_2^2 - r_1^2 \right) \cdot \cfrac{2 \cdot \sin \left( \alpha \right)}{ 3 \cdot \alpha} \cfrac{r_2^3 - r_1^3}{r_2^2 - r_1^2} \\
\frac{56}{2} &= \cfrac{2025 \cdot  \pi \cdot 10^3}{\left(2 \cdot 150\right) \cdot 60 \cdot 10^8}  \cdot \cfrac{2 \cdot \sin \left( \alpha \right)}{3} \left(300^3 - 150^3 \right) \\
\sin \left( \alpha \right) &= 0.503 \\
\alpha &= \frac{1}{6} \pi
\end{align*}
$$

Omdat er wordt gevraagd naar de hoek $\varphi$ tussen $-\cfrac{\pi}{2}$ en $0$ ten opzichte van de $y$-as moeten we de hoek alpha nog even omschrijven.

```{figure} ./lesoefening2_data/phi_bepaling.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
```

De hoek $\varphi$ is dus:

$$
\begin{align*}
\varphi &= - \left(\frac{1}{2} \cdot \pi - \alpha \right)
&= -\frac{1}{3} \cdot \pi
&= -1.05 \, \rm{rad}
\end{align*}
$$

::::

% solution_end