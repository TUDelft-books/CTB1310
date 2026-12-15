# Instructie

De vorige keer hebben we gekeken naar [schuifspanningen in rechthoekige doorsnedes](../shear_rect/instructie.md). In deze instructie breiden we dat uit naar schuifspanningen in algemene dikwandige doorsnedes. Voor niet-rechthoekige dikwandige doorsnede kunnen we hetzelfde model gebruiken, echter komen daar een aantal beperkingen bij en moeten we ook rekening houden met schuifspanningen in andere richtingen dan enkel in de $x$- en $z$-richting. De beperkingen worden eerst behandeld, waarna de schuifspanningen in andere richtingen worden besproken en tot slot hoe op basis van symmetrie een deel van de schuifspanningen kunnen worden bepaald.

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

-   De eerdere aanname waarmee ons model alleen geldig is als de schuifspanningen evenredig verdeeld zijn over het afschuifvlak is voor niet-rechthoekige doorsnedes ook van belang vanwege de variatie in afschuivende delen. Voor elk afschuivend deel geldt dat het model alleen geldig is als de breedte van de het afschuivend deel veel kleiner is dan de hoogte van de afschuivend deel. Voor niet-rechthoekige doorsneden, die verschillende delen kunnen hebben met verschillende breedte-hoogte verhoudingen, kan deze aanname dus ook zorgen voor een ongeldig model voor een **deel** van de doorsnede. 

    In onderstaande doorsnede is het schuifspanningsmodel alleen geldig in het lijf.

    ```{figure} ./instructie_data/samengesteld.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

-   De overgangen van verschillende delen van een doorsnede zijn echter ook problematisch. Uit elasticiteitstheorie blijkt namelijk dat bij overgangen in breedte de schuifspanningen niet meer evenredig verdeeld.

    De getoonde afschuifvlakken in onderstaande figuur zitten dicht bij een (plotselinge) overgang in de breedte van de doorsnede. De schuifspanningen zijn daar dus niet evenredig verdeeld.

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

-   Daarnaast heeft de observatie dat de schuifspanningen dwars op de vrije randen van een doorsnede nul moeten zijn ook invloed op de geldigheid van ons model voor niet-rechthoekige doorsneden. Ons model geeft schuifspanning in de richting loodrecht op het afschuifvlak, maar als de randen van de doorsnede niet in diezelfde lopen loopt een component van de schuifspanning in de richting van de vrije rand. Die component moet daar nul zijn, wat niet gegarandeerd is met ons model.

    In de onderstaande figuren kunnen de verticale spanningen niet matchen met de eis van nulspanningen loodrecht op de twee schuine vrije randen, waarmee het model dus ongeldig is.

    ::::{grid-center} 1 1 2 2
    :::{grid-item-card} Schuifspanningen volgens ons model met horizontale afschuifvlakken
    ```{figure} ./instructie_data/randen_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    :::
    :::{grid-item-card} Nulspanningen loodrecht op de vrije randen
    ```{figure} ./instructie_data/randen_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    :::
    ::::

Daarmee kunnen we de schuifspanningsformule voor dikwandige doorsneden dus alleen toepassen op afschuivende vlakken:

- die door delen gaan waar de breedte veel kleiner is dan de hoogte
- die ver af liggen van overgangen in breedte van de doorsnede
- waarvan de vrije randen loodrecht op de afschuifvlakken lopen.

## Schuifspanningen in andere richtingen

Tot nu toe hebben we enkel snedes genomen horizontaal in het $y,z$-vlak. Echter kan het schuifspanningsmodel ook in andere richtingen worden toegepast. De schuifspanning die dan wordt berekend is de schuifspanning loodrecht op het snedevlak en evenwijdig aan de rand. De eerder besproken aannames en beperkingen blijven daarbij geldig:

```{figure} ./instructie_data/nonz_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

Hierbij gelden een aantal implicaties:

-   Voor verticale afschuifvlakken (in horizontale doorsnededelen) geldt dat de schuifspanningen linear verlopen in de horizontale richting van het constructiedeel:

    :::{figure} ./instructie_data/nonz_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    :::

    Dit kan op vergelijkbare wijze worden afgeleid als het parabolisch verband wat werd gevonden voor horizontale afschuifvlakken in verticale delen.

    ::::::{volledige-afleiding}

    Om het schuifspanningsverloop te bepalen, kunnen we de formule voor de gemiddelde schuifspanning herschrijven door het statisch moment uit te werken voor een variërend afschuivend deel op het horizontale doorsnededeel:

    $$
    \begin{align*}
    \tau_{\rm{gem}} &= -\cfrac{V_z \, S_{z}^{\rm{a}}}{b \, I_{zz}} \\
    \tau_{\rm{gem}} &= -\cfrac{V_z \, {\int_{A^{\rm{a}}} z \, dA^{\rm{a}}}}{b \, I_{zz}} \\
    \tau_{\rm{gem}} &= -\cfrac{V_z \, \underbrace{z \int_{A^{\rm{a}}} \, dA^{\rm{a}}}_{z \rm{ \, is \, even \, groot \, voor \, elke \, horizontale \,} dA^{\rm{a}} }}{b \, I_{zz}} \\
    \tau_{\rm{gem}} &= -\cfrac{V_z \, z \, A^{\rm{a}}}{b \, I_{zz}}
    \end{align*}
    $$

    Waarmee de spanning alleen maar toeneemt door de lineair toenemende waarde van $A^{\rm{a}}$.

    ::::::

-   In plaats van $h \gg b$ geldt voor gekromde delen van de constructie dat $R \gg b$ moet gelden, met $R$ de straal van kromming van het gekromde deel.

:::::{example}

In onderstaande figuur is links de kromming te sterk om een evenredige schuifspanningsverdeling te garanderen, terwijl dat rechts wel het geval is.

```{figure} ./instructie_data/rondingen.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::::

In theorie zouden ook niet-vlakke afschuifvlakken kunnen worden genomen, maar dat vereist kennis uit de elasticiteitstheorie om evenredige verdelingen te kunnen garanderen. Daarom beperken we ons tot vlakke afschuifvlakken.

:::::{example}

In onderstaande figuur zijn mogelijke gekromde afschuifvlakken getoond.

```{figure} ./instructie_data/curved.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::::

Geknikt afschuifvlakken zijn wel toegestaan, zolang elk vlakdeel maar loodrecht op de randen staat en voldoen aan de andere voorwaarden. Als een symmetrische doorsnede symmetrisch wordt doorgesneden, kunnen we uitgaan van een evenredig verdeelde schuifspanning op elk vlakdeel.

:::::{example}

In onderstaande figuur is een mogelijke geknikte afschuifvlak getoond.

```{figure} ./instructie_data/geknikt.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::::

## Symmetrie zonder schuifspanningsmodel

Ongeacht dat de richting van de schuifspanningen en daarmee de richting van het afschuifvlak niet altijd te bepalen zijn, kunnen we vanwege symmetrie op sommige delen van de doorsnede wel de richting bepalen (zonder waarde). In het middel van de getoonde doorsnedes moet de schuifspanning wel verticaal lopen, anders is er geen symmetrisch schuifspanningsverloop mogelijk.

:::::{example}

In onderstaande doorsnedes is de richting van de schuifspanningen dus bekend in het midden van de doorsnede vanwege symmetrie.

```{figure} ./instructie_data/werklijn_bekend.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

:::::
