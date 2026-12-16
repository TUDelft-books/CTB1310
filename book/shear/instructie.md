# Instructie

De vorige keer hebben we gekeken naar [schuifspanningen in rechthoekige doorsnedes](../shear_rect/instructie.md). In deze instructie breiden we dat uit naar schuifspanningen in algemene dikwandige doorsnedes. Voor niet-rechthoekige dikwandige doorsnede kunnen we hetzelfde model en [stappenplan](stappenplan_schuifspanningen) gebruiken, echter komen daar een aantal beperkingen bij en moeten we ook rekening houden met schuifspanningen in andere richtingen dan enkel in de $x$- en $z$-richting. De beperkingen worden eerst behandeld, waarna de schuifspanningen in andere richtingen worden besproken en tot slot hoe op basis van symmetrie een deel van de schuifspanningen kunnen worden bepaald.

:::{note}
In deze instructie gaan we telkens uit van een belasting in de $z$-richting.
:::

## Beperkingen van het model

Onze schuifspanningsmodel is gebaseerd op een aantal aannames om van snedekrachten naar spanningen te komen. Een meer geavanceerde manier om spanningen in constructies te bepalen is met (complexe) elasticiteitstheorie. Vaak wordt die theorie opgelost met computersimulaties, waarmee spanningen op elk punt in de doorsnede kunnen worden bepaald. Met behulp van deze simulaties zijn de beperkingen van ons model onderzocht.

Hieronder is een voorbeeld van simulatie getoond op basis van elasticiteitstheorie op doorsnedeniveau. De vectoren geven de richting aan van de schuifspanningen en de kleur en grootte de absolute waarde (donkerblauw lage waarde, donkerrood hoge waarde).

````{figure-start}
:bib: IDEAStatiCa_shear_RCS
:show: author, license, copyright, source
:placement: caption
:name: simulation_shear_stresses
:class: dark-light
````

:::::{grid-center}

::::{grid-item}
:columns: auto
```{image} ./instructie_data/RC-B_05_34_1.png
:width: 200px
```
::::

::::{grid-item}
:columns: auto
```{image} ./instructie_data/RC-B_05_34_2.png
:width: 200px
```
::::

::::{grid-item}
:columns: auto
```{image} ./instructie_data/RC-B_05_34_3.png
:width: 200px
```
::::

:::::
````{figure-end}
````

De beperkingen van ons model voor niet-rechthoekige dikwandige doorsneden zijn de volgende:

-   De eerdere aanname waarmee ons model alleen geldig is als de schuifspanningen evenredig verdeeld zijn over het afschuifvlak is voor niet-rechthoekige doorsnedes ook van belang vanwege de variatie in afschuivende delen.

    ::::::{assumption}

    Voor elk afschuivend deel geldt dat het model alleen geldig is als de breedte van de het afschuivend deel veel kleiner is dan de hoogte van de afschuivend deel. Voor niet-rechthoekige doorsneden, die verschillende delen kunnen hebben met verschillende breedte-hoogte verhoudingen, kan deze aanname dus ook zorgen voor een ongeldig model voor een **deel** van de doorsnede. 

    In onderstaande doorsnede is het schuifspanningsmodel alleen geldig in het lijf.

    ```{figure} ./instructie_data/samengesteld.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

-   De overgangen van verschillende delen van een doorsnede zijn echter ook problematisch. Uit elasticiteitstheorie blijkt namelijk dat bij overgangen in breedte de schuifspanningen niet meer evenredig verdeeld.

    ::::::{assumption}
    Het schuifspanningsmodel is daarom niet geldig in de buurt van plotselinge overgangen in breedte van de doorsnede:

    ::::{grid-center}
    :::{grid-item}
    :columns: auto
    ```{figure} ./instructie_data/bsprong_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    :::
    :::{grid-item}
    :columns: auto
    ```{figure} ./instructie_data/bsprong_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::

    ::::::

## Schuifspanningen in andere richtingen

Tot nu toe hebben we enkel snedes genomen horizontaal in het $y,z$-vlak. Echter kan het schuifspanningsmodel ook in andere richtingen worden toegepast. De schuifspanning die dan wordt berekend is de schuifspanning loodrecht op het snedevlak en evenwijdig aan de rand. De eerder besproken aannames en beperkingen blijven daarbij geldig:

```{figure} ./instructie_data/nonz_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

Voor degelijke snedes is er één aanname die net iets anders vorm krijgt, specifiek in het geval van ronde delen van de doorsnede:

::::::{assumption}
In plaats van $h \gg b$ geldt voor gekromde delen van de constructie dat $R \gg b$ moet gelden, met $R$ de straal van kromming van het gekromde deel.

In onderstaande figuur is links de kromming te sterk om een evenredige schuifspanningsverdeling te garanderen, terwijl dat rechts wel het geval is.

:::::{grid-center}

::::{grid-item-card} $R \cancel{ \gg} b$
:columns: 12 12 6 6

```{figure} ./instructie_data/rondingen_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

::::

::::{grid-item-card} $R \gg b$
:columns: 12 12 6 6

```{figure} ./instructie_data/rondingen_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

::::
:::::

::::::

Daarnaast gelden een aantal implicaties:

-   Voor verticale afschuifvlakken (in horizontale doorsnededelen) geldt dat de schuifspanningen linear verlopen in de horizontale richting van het constructiedeel:

    :::{figure} ./instructie_data/nonz_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    :::

    Dit kan op vergelijkbare wijze worden afgeleid als het parabolisch verband wat werd gevonden voor horizontale afschuifvlakken in verticale delen.

    ::::::{volledige-afleiding}

    Om het schuifspanningsverloop te bepalen, kunnen we de formule voor de gemiddelde schuifspanning herschrijven door het statisch moment uit te werken voor een variërend afschuivend deel op het horizontale doorsnededeel:

    :::{figure} ./instructie_data/lineair.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    :::

    $$
    \begin{align*}
    \tau_{\rm{gem}} &= -\cfrac{V_z \, S_{z}^{\rm{a}}}{b \, I_{zz}} \\
    \tau_{\rm{gem}} &= -\cfrac{V_z \, {\int_{A^{\rm{a}}} z \, dA^{\rm{a}}}}{b \, I_{zz}} \\
    \tau_{\rm{gem}} &= -\cfrac{V_z \, \underbrace{z \int_{A^{\rm{a}}} \, dA^{\rm{a}}}_{z \rm{ \, is \, even \, groot \, voor \, elke \, stukje \,} dA^{\rm{a}} }}{b \, I_{zz}} \\
    \tau_{\rm{gem}} &= -\cfrac{V_z \, z \, A^{\rm{a}}}{b \, I_{zz}}
    \end{align*}
    $$

    Waarmee de spanning alleen maar toeneemt door de lineair toenemende waarde van $A^{\rm{a}}$.

    ::::::

-   In theorie zouden ook niet-vlakke afschuifvlakken kunnen worden genomen, maar dat vereist kennis uit de elasticiteitstheorie om evenredige verdelingen te kunnen garanderen. Daarom beperken we ons tot vlakke afschuifvlakken:

    :::::{grid-center}

    ::::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/curved_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::
    
    ::::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/curved_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::
    :::::

-   Geknikt afschuifvlakken zijn wel toegestaan, zolang elk vlakdeel maar loodrecht op de randen staat en voldoen aan de andere voorwaarden. Als een symmetrische doorsnede symmetrisch wordt doorgesneden, kunnen we uitgaan van een evenredig verdeelde schuifspanning op elk vlakdeel:

    ```{figure} ./instructie_data/geknikt.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

## Symmetrie

Los van het schuifspanningsmodel, kunnen we vanwege symmetrie op sommige delen van de doorsnede direct de richting bepalen. Op de symmetrieas van een doorsnede moet de schuifspanning namelijk altijd in de richting van de symmetrieas lopen of gelijk zijn aan 0, anders is er geen symmetrisch schuifspanningsverloop mogelijk.

:::::{grid-center}

::::{grid-item}
:columns: auto

```{figure} ./instructie_data/werklijn_bekend_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```
::::

::::{grid-item}
:columns: auto

```{figure} ./instructie_data/werklijn_bekend_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```
::::
:::::

Daarnaast moet het schuifspanningsprofiel symmetrisch zijn over de symmetrieas:

:::::{grid-center}

::::{grid-item-card} Symmetrisch schuifspanningsprofiel
:columns: auto

```{figure} ./instructie_data/spiegel_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```
::::

::::{grid-item-card} Asymmetrisch schuifspanningsprofiel
:columns: auto

```{figure} ./instructie_data/spiegel_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```
::::
:::::