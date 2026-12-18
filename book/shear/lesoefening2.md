# Begeleide oefening 3

Gegeven is de volgende doorsnede:

```{figure-start} ./lesoefening2_data/voorbeeld.svg
:class: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
```
Met daarop een dwarskracht van $2025 \cdot \pi \, \rm{kN}$ naar beneden.
```{figure-end}
```

````{question-multiple-choice}
:variant: multiple-select
:columns: 2

Gegeven zijn vier mogelijke schuifspanningsverdelingen.

Welk schuifspanningsverlo(o)p(en) kan/kunnen juist zijn?

---
[x]
```{figure} ./lesoefening2_data/optie_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
[ ]
```{figure} ./lesoefening2_data/optie_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
> Dit schuifspanningsverloop hoort bij wringing, wat later in dit vak nog behandeld zou worden.
[ ]
```{figure} ./lesoefening2_data/optie_3.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
> Bij een symmetrisch afschuivend deel moet het statisch moment wel $0$ zijn in de verticale snedes en toenemen tot de maximale waarde voor een horizontale snede.

Daarnaast is de schuifspanning in dit geval niet evenredig verdeeld over de afschuifvlakken
[ ]
```{figure} ./lesoefening2_data/optie_4.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
> In dit geval zijn er allerlei schuifspanningen op vrije randen.
---
````

````{question-multiple-choice}
:variant: multiple-select
:columns: 2

Neem aan dat aan alle aannames van het schuifspanningsmodel is voldaan. Welke snede geeft een geldige uitkomst?

---
[x]
```{figure} ./lesoefening2_data/variant_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
[ ]
```{figure} ./lesoefening2_data/variant_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
> Dit is een asymmetrische afschuivend deel.
[ ]
```{figure} ./lesoefening2_data/variant_3.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
> Dit is een asymmetrische afschuivend deel.
[x]
```{figure} ./lesoefening2_data/variant_4.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:class: no-zoomies
```
---
````

```{question-short-answer}
:variant: gaps


Bepaal de doorsnedegrootheden

---
MRPE[67500\cdot \pi;0.0025;6]
MRP[59.6;0.0025]
^^^
?
$A =$ {gap} $ \, \rm{mm}^2$

$I_{\rm{zz}} \approx $ {gap} $\rm{dm}^4$
---
```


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
&\approx 59.6 \, \rm{dm^4}
\end{align*}
$$

::::

% solution_end

:::::{exercise}

De berekening van het statisch moment van het afschuivende gedeelte is een uitdaging.

Ga uit van het volgende afschuivend deel waarvan de grootte gedefiniëerd is als functie van $\varphi$:

```{figure} ./lesoefening2_data/statisch_moment.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_3
:figclass: sticky-margin
```

```{question-multiple-choice-inline}
:variant: single-select
:columns: 1 1 3 3

Welke van de volgende formules is/zijn correct voor het statisch moment van dat afschuivende gedeelte?

---
[x] $S_z^{\rm{a}} = \int\limits_{A^{\rm{a}}} z dA^{\rm{a}}$
[ ] $S_z^{\rm{a}} = \int\limits_{A^{\rm{a}}} z^2 dA^{\rm{a}}$
> $\int\limits_A z^2 dA$ is de formule voor $I_{zz}$ in plaats van $S_z$
[ ] $S_z^{\rm{a}} = \int\limits_{A^{\rm{a}}} z^3 dA^{\rm{a}}$
> Deze formule bevat geen zinnige informatie: $\int\limits_A z^3 dA$ is geen doorsnedegrootheid.
---
```

```{question-multiple-choice-inline}
:variant: single-select
:columns: 1 2 2 2

Welke van de volgende formules is/zijn correct voor het statisch moment van dat afschuivende gedeelte?

---
[ ] $S_z^{\rm{a}} = \int\limits_{\rm{?}}\int\limits_{150}^{300} z dr d\theta$
> In poolcoördinaten geldt $dA = r dr d\theta$. $r$ ontbreekt.
[ ] $S_z^{\rm{a}} = \int\limits_{\rm{?}}\int\limits_{150}^{300} z^2 dr d\theta$
> In poolcoördinaten geldt $dA = r dr d\theta$. $r$ ontbreekt en er staat een $z^2$ in plaats van een $z$.
[x] $S_z^{\rm{a}} = \int\limits_{\rm{?}}\int\limits_{150}^{300} z r dr d\theta$
[ ] $S_z^{\rm{a}} = \int\limits_{\rm{?}}\int\limits_{150}^{300} z\theta dr d\theta$
> In poolcoördinaten geldt $dA = r dr d\theta$. Er staat een $\theta$ in plaats van een $r$.
---
```

`````{question-multiple-choice-inline}
:variant: single-select
:columns: 1 2 2 2


Welke van de volgende formules is/zijn correct voor het statisch moment van dat afschuivende gedeelte?
---
[x] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi-\varphi}\int\limits_{150}^{300} z r dr d \theta$
[ ] $S_z^{\rm{a}} = \int\limits_{-\varphi}^{+ \varphi}\int\limits_{150}^{300} z r dr d \theta$
> Deze grenzen zijn symmetrisch rondom $\theta=0$ (de $x$-as), terwijl het afschuivend deel symmetrisch is rondom de $z$-as, dus rondom $\theta=\frac{\pi}{2}$.
[ ] $S_z^{\rm{a}} = \int\limits_{\frac{\pi}{2}-\varphi}^{\frac{\pi}{2}+\varphi}\int\limits_{150}^{300} z r dr d \theta$
> Deze grenzen geven een hoek van $2\varphi$. De hoek van het afschuivende gebied is $\pi-2\varphi$.
[ ] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi+\varphi}\int\limits_{150}^{300} z r dr d \theta$
> Deze grenzen geven een halve cirkel van $\pi$ in plaats van een hoek van $\pi-2\varphi$.
[ ] $S_z^{\rm{a}} = \int\limits_{\pi-\varphi}^{\varphi}\int\limits_{150}^{300} z r dr d \theta$
> De hoekgrenzen staan omgekeerd; dit geeft het tegengestelde teken van het statisch moment.
---
`````

```{question-multiple-choice-inline}
:variant: single-select
:columns: 1 1 2 2


Welke van de volgende formules is/zijn correct voor het statisch moment van dat afschuivende gedeelte?

---
[ ] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi-\varphi}\int\limits_{150}^{300} r^3 \sin \left(\varphi\right) dr d \varphi$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[x] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi-\varphi}\int\limits_{150}^{300} r^2 \sin \left(\varphi\right) dr d \varphi$
[ ] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi-\varphi}\int\limits_{150}^{300} r \sin \left(\varphi\right) dr d \varphi$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[ ] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi-\varphi}\int\limits_{150}^{300} r^3 \cos \left(\varphi\right) dr d \varphi$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[ ] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi-\varphi}\int\limits_{150}^{300} r^2 \cos \left(\varphi\right) dr d \varphi$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
[ ] $S_z^{\rm{a}} = \int\limits_{\varphi}^{\pi-\varphi}\int\limits_{150}^{300} r \cos \left(\varphi\right) dr d \varphi$
> $z$ is gelijk aan $r \sin \left( \varphi \right)$
---
```


```{question-short-answer-inline}
:variant: gaps

Wat is het statisch moment $S_z^{\rm{a}}$ van het afschuivende gedeelte als functie van $\varphi$ met $\varphi$ in radialen?
---
M[15.75 \cos \varphi]
^^^
?
$\left| S^{\rm{a}}_z \right| =$ {gap} $\rm{dm}^3$
---
```

:::::

% solution_start

:::{uitwerking}

$$
\begin{align*}
S_z^{\rm{a}}&= \int\limits_{A^{\rm{a}}} z dA^{\rm{a}} \\
&=\int_{\varphi}^{\pi-\varphi}\int_{150}^{300}
r^2\sin\theta\,dr\,d\theta\\
&=\left[\frac{r^3}{3}\right]_{150}^{300}
\left[-\cos\left(\theta\right)\right]_{\varphi}^{\pi-\varphi}\\
&=\frac{300^3-150^3}{3} \cdot \left(-\cos\left(\pi-\varphi\right)- \left( -\cos\left(\varphi\right)\right)\right)\\
&=\frac{300^3-150^3}{3} \cdot 2 \cdot \cos\left(\varphi\right)\\
&= 15.75 \cdot 10^6 \cdot \cos \left( \varphi \right) \, \rm{mm}^3\\
&= 15.75 \cdot \cos \left( \varphi \right) \, \rm{dm}^3
\end{align*}
$$

:::

% solution_end


```{question-short-answer}
:variant: gaps


Bepaal de maximale schuifspanning

---
M[15.75]
MAP[56;0.025]
^^^
?
- $\left| S^{\rm{a}}_z \right| =$ {gap} $\rm{dm}^3$ 
- $\tau =$ {gap} $\rm{kPa}$ (ga uit van een positief getal voor een schuifspanning omlaag)
---
```

% solution_start

::::{uitwerking}

De maximale schuifspanning bevindt zich ter hoogte van het normaalkrachtcentrum in $\rm{z} = 0$ met $\varphi = 0$:

$$
S_{z}^{\rm{a}} = 15.75 \cos \left( 0 \right) = 15.75 \, \rm{dm^3}
$$

De dwarskracht is gegeven, deze is $2025 \pi \, \rm{kN}$.

Uiteindelijk kunnen we dan de maximale schuifspanning bepalen:

$$
\begin{align*}
\tau_{\rm{max}} &= \cfrac{V_{z} \cdot S_{z}^{\rm{a}}}{b \cdot I_{zz}} \\
&= \cfrac{2025 \pi \cdot 10^3 \, \cdot 15.75 \cdot 10^6}{\left(2 \cdot 150\right) \cdot 59.6 \cdot 10^8} \\
&= 56 \, \rm{MPa}
\end{align*}
$$

Omdat de dwarskracht naar beneden wijst is de schuifspanning ook omlaag gericht.

::::

% solution_end


```{question-short-answer}
:variant: gaps

Waar is de schuifspanning de helft van de maximale waarde uitgedrukt als hoek van het afschuifvlak $\varphi$ tov het assenstelsel tussen $-\cfrac{\pi}{2}$ en $0$ ten opzichte van de $y$-as?

---
MRPE[-\cfrac{1}{3} \cdot \pi;0.0025;3]
^^^
?
$\varphi =$ {gap} $\rm{rad}$
---
```

% solution_start

::::{uitwerking}

We willen de hoek $\varphi$ vinden uit de formule van het statisch moment waarbij de schuifspanning precies gehalveerd is ten opzichte van de maximale schuifspanning. 

$$
\begin{align*}
\frac{1}{2} \cdot \cfrac{V_{z} \cdot 15.75 \cdot 10^6}{b \cdot I_{zz}} &= \cfrac{V_{z} \cdot 15.75 \cdot 10^6 \cos \left( \varphi \right)}{b \cdot I_{zz}} \\
\frac{1}{2} &= \cos \left( \varphi \right) \\
\varphi &= - \frac{1}{3} \pi
\end{align*}
$$


::::

% solution_end