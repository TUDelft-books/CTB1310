# Begeleide oefening 2

In deze oefening duiken we dieper in de afleiding van het model voor schuifspanningen.

:::::{exercise}
In de afleiding van het model voor schuifspanningen is er geen verdeelde belasting meegenomen op het infinitesimaal stukje balk. Stel dat is wel zo:

```{figure} ./lesoefening0/wel_q.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_rect
:figclass: sticky-margin
```

::::{question-multiple-choice-inline}
:variant: single-select

Welk vrijlichaamsschema is correct?

---
[x] ```{figure} ./lesoefening0/Vz_1.svg
:align: center
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_rect
:number:
:name: Vz_1
:class: no-zoomies
```

[ ] ```{figure} ./lesoefening0/Vz_2.svg
:align: center
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_rect
:number:
:class: no-zoomies
```
> Kan dit vrijlichaamsschema in evenwicht zijn?
---

::::

::::{question-multiple-choice-inline}
:variant: single-select
:columns: 3

Wat is de waarde van $\Delta V$ in het vrijlichaamsschema?

---
[ ] $q \cdot \Delta x$
> Werkt het verticaal evenwicht eens uit.
[ ] $0$
> Werkt het verticaal evenwicht eens uit.
[x] $-q \cdot \Delta x$
---

::::

Het krachtenevenwicht in de $x$-richting gaf dit (zie {ref}`de volledige afleiding <afleiding>`):

$$
\begin{align*}
\sum F_x &= 0 \\
-\int_{A^{\rm{a}}_{\rm{links}}} \sigma_{\rm{links}} \, dA^{\rm{a}}_{\rm{links}} + \int_{A^{\rm{a}}_{\rm{rechts}}} \sigma_{\rm{rechts}} \, dA^{\rm{a}}_{\rm{rechts}} + \int_{A^{\parallel}} \sigma_{zx} \left( x,y\right) \, dA^{\parallel} &= 0 \\
\sigma_{zx,\rm{gem}} &= -\cfrac{V_z \, S_{z}^{\rm{a}}}{b \, I_{zz}}
\end{align*}
$$

::::{question-multiple-choice-inline}
:variant: single-select
:columns: 1

Wat verandert er aan dit krachtenevenwicht en het eindantwoord voor $\sigma_{zx,\rm{gem}}$?

---
[ ] Er komt een extra term bij in het eindantwoord.
> In welke richting wordt het evenwicht genomen? Zie {ref}`de afleiding van het model <krachtenevenwicht-langrichting>`.
[ ] Er komt een extra term bij in het krachtenevenwicht, maar het eindantwoord blijft hetzelfde.
> In welke richting wordt het evenwicht genomen? Zie {ref}`de afleiding van het model <krachtenevenwicht-langrichting>`.
[x] Er verandert niets aan het krachtenevenwicht en het eindantwoord.
---

::::

::::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Voor het vrijlichaamsschema zoals je dat eerder opstelde:

:::{fetch} {ref}`vrijlichaamsschema <Vz_1>`
:::

Welke formule(s) is/zijn correct voor de spanningen aan de rechterkant?

---
[x] $\sigma_{zx,\rm{gem}} = -\cfrac{V_z \, S_{z}^{\rm{a}}}{b \, I_{zz}}$
[x] $\sigma_{zx,\rm{gem}} = -\cfrac{\left(V_z + \Delta V \right) \, S_{z}^{\rm{a}}}{b \, I_{zz}}$
[x] $\sigma_{zx,\rm{gem}} = \lim_{\Delta x \to 0} \left( -\cfrac{\left(V_z + \Delta V \right) \, S_{z}^{\rm{a}}}{b \, I_{zz}} \right)$
^^^
! Probeer het opnieuw! Je hebt minstens één correcte optie gemist. Voor $\lim_{\Delta x \to 0}$ geldt dat $\Delta V \to 0$.
---

::::

:::::

```{hide-sticky-margin}
```

::::{question-multiple-choice}
:variant: multiple-select
:columns: 1

Welk van de volgende is/zijn **geen** aanname(s) die gedaan voor de geldigheid van ons model $\sigma_{zx,\rm{gem}} = -\cfrac{V_z \, S_{z}^{\rm{a}}}{b \, I_{zz}}$?

---
[ ] Afschuifvervorming wordt genegeerd
> Deze aanname is onderdeel van ons model voor schuifspaningen, zie {ref}`hier <negeer-afschuiving>`
[x] De dwarskracht is constant over de lengte van de balk
[ ] De doorsnede blijft vlak na vervorming
> Deze aanname is onderdeel van het model voor buigspanningen, die gebruikt wordt in het model voor schuifspanningen, zie {ref}`hier <aannames-normaalspanningen>`.
[ ] De doorsnede blijft loodrecht op 'vezels' staan
> Deze aanname is onderdeel van het model voor buigspanningen, die gebruikt wordt in het model voor schuifspanningen, zie {ref}`hier <aannames-normaalspanningen>`.
[ ] Het rekverloop is lineair
> Deze aanname is onderdeel van het model voor buigspanningen, die gebruikt wordt in het model voor schuifspanningen, zie {ref}`hier <aannames-normaalspanningen>`.
[ ] Het materiaal is lineair-elastisch
> Deze aanname is onderdeel van het model voor buigspanningen, die gebruikt wordt in het model voor schuifspanningen, zie {ref}`hier <aannames-normaalspanningen>`.
[ ] Het assenstelsel grijpt aan in het normaalkrachtencentrum
> Deze aanname is onderdeel van het model voor buigspanningen, die gebruikt wordt in het model voor schuifspanningen, zie {ref}`hier <aannames-normaalspanningen>`.
[ ] De doorsnede is symmetrisch
> Deze aanname is onderdeel van het model voor buigspanningen, die gebruikt wordt in het model voor schuifspanningen, zie {ref}` hier <aannames-normaalspanningen>`.
[x] De doorsnede is rechthoekig
> Hoewel we dit model hebben afgeleid voor een rechthoekige doorsnede, hebben we dat niet expliciet aangenomen.
[ ] De doorsnede heeft een homogene verdeling van rekstijfheid $E$
> Deze aanname is onderdeel van het model voor buigspanningen, die gebruikt wordt in het model voor schuifspanningen, zie {ref}`hier <aannames-normaalspanningen>`.
[ ] De hoogte van de doorsnede is veel hoger dan de breedte
> Dit is een aanname die we hebben gedaan voor de afleiding van het model voor schuifspanningen, zie {ref}`hier <hggb>`.
[x] De doorsnede is dunwandig
> Hoewel we dit model hebben afgeleid voor een massieve doorsnede, hebben we dat niet expliciet aangenomen.
[ ] De doorsnede is prismatisch
> Dit is een aanname die we hebben gedaan voor de afleiding van het model voor schuifspanningen, zie {ref}`hier <prismatisch>`.
[ ] Het afschuivend deel is loodrecht op de randen van de doorsnede
> Dit is een aanname die we hebben gedaan voor de afleiding van het model voor schuifspanningen, zie {ref}`hier <loodrecht>`.
[x] De schuifspanning varieert parabolisch over de hoogte van de doorsnede
> Dit is geen aanname, maar een resultaat van de afleiding voor rechthoekige doorsneden.
[x] De schuifspanning varieert lineair over de hoogte van de doorsnede
> Bij een rechthoekige doorsnede is het verloop parabolisch, maar ook dat is geen aanname maar een resultaat
[x] De schuifspanning is uniform over de gehele dwarsdoorsnede
> We komen juist tot een niet-uniforme verdeling van schuifspanningen over de doorsnede!
---

::::

:::::{exercise}
Stel het assenstelsel wordt $90 \degree$ gedraaid om de $x$-as:

```{figure} ./lesoefening0/y-richting.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_rect
```

::::{question-multiple-choice-inline}
:variant: single-select
:columns: 3

Wat is de naam van deze spanning?


```{figure} ./lesoefening0/spanningen_section-1-y.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_rect
```

---
[x] $\sigma_{xy}$
[ ] $\sigma_{yx}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{yz}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{zy}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{xz}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{zx}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{xx}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{yy}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{zz}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
---

::::

::::{question-multiple-choice-inline}
:variant: single-select
:columns: 3

Wat is de formule voor de spanning op de linker dwarsdoorsnede?

```{figure} ./lesoefening0/spanningen_section-2-y.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_rect
```

---
[ ] $\sigma_{xx} = \cfrac{M_x \cdot x}{I_{xx}}$
> $M_x$ is geen buigend moment, de coördinaat $x$ is geen coördinaat in de doorsnede en $I_{xx}$ is geen traagheidsmoment voor buiging.
[x] $\sigma_{xx} = \cfrac{M_y \cdot y}{I_{yy}}$
[ ] $\sigma_{yy} = \cfrac{M_y \cdot y}{I_{yy}}$
> $\sigma_{yy}$ is onze balkmodellen altijd gelijk aan $0$.
[ ] $\sigma_{yy} = \cfrac{M_z \cdot z}{I_{zz}}$
> $\sigma_{yy}$ is onze balkmodellen altijd gelijk aan $0$. De rechterzijde is gelijk aan het buigmodel voor buiging in de $z$-richting, maar hier is het buigmodel voor buiging in de $y$-richting nodig.
[ ] $\sigma_{zz} = \cfrac{M_z \cdot z}{I_{zz}}$
> $\sigma_{zz}$ is onze balkmodellen altijd gelijk aan $0$. De rechterzijde is gelijk aan het buigmodel voor buiging in de $z$-richting, maar hier is het buigmodel voor buiging in de $y$-richting nodig.
[ ] $\sigma_{zz} = \cfrac{M_x \cdot x}{I_{xx}}$
> $\sigma_{zz}$ is onze balkmodellen altijd gelijk aan $0$. Daarnaast is $M_x$ geen buigend moment, de coördinaat $x$ is geen coördinaat in de doorsnede en $I_{xx}$ is geen traagheidsmoment voor buiging.
---

::::

::::{question-multiple-choice-inline}
:variant: single-select
:columns: 3

Wat is de naam van de spanning op het $A^{\parallel}$-vlak?

```{figure} ./lesoefening0/spanningen_afschuivend-1-y.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_rect
```

---
[ ] $\sigma_{xy}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[x] $\sigma_{yx}$
[ ] $\sigma_{yz}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{zy}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{xz}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
[ ] $\sigma_{zx}$
> Op welk vlak werkt de spanning? En in welke richting? Zie {ref}`de definitie van de spanning <definitie-spanning>`.
---

::::

::::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1 2 2 3

Wat is/zijn dan de formule(s) voor de schuifspanning?

---
[x] $\sigma_{xy,\rm{gem}} = -\cfrac{V_y \, S_{y}^{\rm{a}}}{b \, I_{yy}}$
[x] $\sigma_{yx,\rm{gem}} = -\cfrac{V_y \, S_{y}^{\rm{a}}}{b \, I_{yy}}$
[ ] $\sigma_{yz,\rm{gem}} = -\cfrac{V_y \, S_{y}^{\rm{a}}}{b \, I_{yy}}$
> Welke spanningen heb je in de vorige vragen geïdentificeerd?
[ ] $\sigma_{zy,\rm{gem}} = -\cfrac{V_y \, S_{y}^{\rm{a}}}{b \, I_{yy}}$
> Welke spanningen heb je in de vorige vragen geïdentificeerd?
[ ] $\sigma_{xz,\rm{gem}} = -\cfrac{V_y \, S_{y}^{\rm{a}}}{b \, I_{yy}}$
> Welke spanningen heb je in de vorige vragen geïdentificeerd?
[ ] $\sigma_{zx,\rm{gem}} = -\cfrac{V_y \, S_{y}^{\rm{a}}}{b \, I_{yy}}$
> Welke spanningen heb je in de vorige vragen geïdentificeerd?
^^^
! Probeer het opnieuw! Je hebt minstens één correcte optie gemist.

Welke spanningen zijn per definitie gelijk aan elkaar? Zie {ref}`het bewijs daarvan <spanningen-gelijk>`.
---

::::

::::{question-multiple-choice-inline}
:variant: multiple-select
:columns: 1

Welke van de aannames is/zijn eigenlijk niet geldig voor deze situatie?

---
[ ] Afschuifvervorming wordt genegeerd
[ ] De doorsnede blijft vlak na vervorming
[ ] De doorsnede blijft loodrecht op 'vezels' staan
[ ] Het rekverloop is lineair
[ ] Het materiaal is lineair-elastisch
[ ] Het assenstelsel grijpt aan in het normaalkrachtencentrum
[ ] De doorsnede is symmetrisch
[ ] De doorsnede is rechthoekig
[ ] De doorsnede heeft een homogene verdeling van rekstijfheid $E$
[x] De hoogte van de doorsnede is veel hoger dan de breedte
[ ] De doorsnede is dunwandig
[ ] De doorsnede is prismatisch
[ ] Het afschuivend deel is loodrecht op de randen van de doorsnede!
^^^
> Probeer het opnieuw! Je hebt minstens één verkeerde optie geselecteerd.

De doorsnede is nog volledig hetzelfde, alleen de oriëntatie is anders. Op welke aanname is dat van invloed?
& Probeer het opnieuw! Je hebt minstens één verkeerde optie geselecteerd en minstens één correcte optie gemist.

De doorsnede is nog volledig hetzelfde, alleen de oriëntatie is anders. Op welke aanname is dat van invloed?
---

::::

:::::
