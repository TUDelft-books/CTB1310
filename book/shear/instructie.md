# Instructie

De vorige keer hebben we gekeken naar [schuifspanningen in rechthoekige doorsnedes](../shear_rect/instructie.md). In deze instructie breiden we dat uit naar schuifspanningen in algemene dikwandige doorsnedes. Voor niet-rechthoekige dikwandige doorsnede kunnen we hetzelfde model en [stappenplan](stappenplan_schuifspanningen) gebruiken, echter komen daar een aantal beperkingen bij en moeten we ook rekening houden met schuifspanningen in andere richtingen dan enkel in de $x$- en $z$-richting.

:::{note}
In deze instructie gaan we telkens uit van een dwarskracht in de $z$-richting.
:::

Het maken van een afschuivend deel werkt net zo goed op niet-rechthoekige dikwandige doorsnede:

```{figure} ./instructie_data/snedes.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
:name: snedes
```

De schuifspanning die dan wordt berekend zijn nog steeds op de snedevlakken, maar in andere richtingen dan voorheen:

```{figure} ./instructie_data/spanningen.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
```

Voordat we naar de aannames en implicaties kijken, is het handig om eerst het begrip van symmetrie te behandelen.

## Symmetrie

Los van het schuifspanningsmodel, kunnen we vanwege symmetrie op sommige delen van de doorsnede direct de richting bepalen.

-   Op de symmetrieas van een doorsnede moet de schuifspanning namelijk altijd in de richting van de symmetrieas lopen of gelijk zijn aan 0, anders is er geen symmetrisch schuifspanningsverloop mogelijk. Dus voor een doorsnede die symmetrisch is rondom de $z$-as en belast worden in de $z$-richting, is er symmetrie over de $z$-as en kan de richting en/of waarde op de symmetrieas/$z$-as direct worden bepaald.

    :::::::{grid-center}

    ::::::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/werklijn_bekend_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::::

    ::::::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/werklijn_bekend_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::::
    :::::::

-   Daarnaast moet het schuifspanningsprofiel symmetrisch zijn over de symmetrieas, wat een indicatie geeft van de richtingen waarin de schuifspanningen werken. Dus voor een doorsnede die symmetrisch is rondom de $z$-as, moeten de schuifspanningen aan beide kanten van de van de $z$-as naar boven / naar beneden of naar de symmetrieas of vanaf lopen.

    :::::::{grid-center} 1 2 2 2

    ::::::{grid-item-card} Symmetrisch schuifspanningsprofiel

    :::::{grid-center}
    ::::{grid-item}
    :columns: auto
    ```{figure} ./instructie_data/spiegel_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::

    ::::{grid-item}
    :columns: auto
    ```{figure} ./instructie_data/spiegel_3.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::
    :::::
    ::::::

    ::::::{grid-item-card} Asymmetrisch schuifspanningsprofiel

    :::::{grid-center}
    ::::{grid-item}
    :columns: auto
    ```{figure} ./instructie_data/spiegel_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::

    ::::{grid-item}
    :columns: auto
    ```{figure} ./instructie_data/spiegel_4.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::
    :::::
    ::::::
    :::::::

-   Let op dat de richting van de symmetrieas wel samen moet vallen met de richting van de dwarskracht, anders is er geen symmetrisch schuifspanningsprofiel mogelijk. Als de doorsnede een horizontale symmetrie-as heeft, maar de belasting in de verticale richting werkt is het schuifspanningsprofiel niet symmetrisch over de horizontale as:
    - De schuifspanningen zijn niet $0$ op de symmetrie-as
    - De richting van de schuifspanningen is niet symmetrisch over de symmetrie-as

    :::::{grid-center} 1 2 2 2

    ::::{grid-item-card} Horizontaal symmetrieas bij verticale belasting

    ```{figure} ./instructie_data/Asymmetrie_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    ::::

    ::::{grid-item-card} Verticale symmetrieas bij verticale belasting

    ```{figure} ./instructie_data/Asymmetrie_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    ::::
    :::::


## Beperkingen voor niet-rechthoekige dikwandige doorsneden

De eerder besproken aannames en beperkingen bij rechthoekige doorsnedes zijn nog steeds geldig. Maar moeten wel anders geïnterpreteerd worden. Om deze aannames te toetsen is een meer geavanceerde manier mogelijk om spanningen in constructies te bepalen is met (complexe) elasticiteitstheorie. Vaak wordt die theorie opgelost met computersimulaties, waarmee spanningen op elk punt in de doorsnede kunnen worden bepaald.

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
:name: RC-B_05_34_1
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

De beperkingen die we anders moeten interpreteren zijn de volgende:

-   De eerdere aanname waarmee ons model alleen geldig is als de schuifspanningen evenredig verdeeld zijn over het afschuifvlak is voor niet-rechthoekige doorsnedes ook van belang vanwege de variatie in afschuivende delen.

    ::::::{assumption}

    Voor elk afschuivend deel geldt dat het model alleen geldig is als de breedte van de het afschuivend deel veel kleiner is dan de hoogte van de afschuivend deel. Voor niet-rechthoekige doorsneden, die verschillende delen kunnen hebben met verschillende breedte-hoogte verhoudingen, kan deze aanname dus ook zorgen voor een ongeldig model voor een **deel** van de doorsnede. 

    :::::{grid-center} 1 2 2 2

    ::::{grid-item-card} $h \cancel{ \gg} b$

    ```{figure} ./instructie_data/samengesteld_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    :name: samengesteld_1
    ```

    ::::

    ::::{grid-item-card} $h \gg b$

    ```{figure} ./instructie_data/samengesteld_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    ::::
    :::::

-   Voor deze delen moeten we het begrip van hoogte en breedte beter definiëren.

    ::::::{assumption}
    In de aanname dat $h \gg b$, geldt dat $b$ de breedte is langs het afschuifvlak en $h$ de hoogte loodrecht op het afschuifvlak.

    :::::{grid-center} 1 2 2 2

    ::::{grid-item-card} $h \cancel{ \gg} b$

    :::{fetch} {ref}`samengesteld_1`
    :::

    ::::

    ::::{grid-item-card} $h \gg b$

    ```{figure} ./instructie_data/hb.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    ::::
    :::::

    ::::::

-   En voor gekromde constructiedelen moeten we deze hoogte en breedte ook opnieuw definiëren:

    ::::::{assumption}
    In plaats van $h \gg b$ geldt voor gekromde delen van de constructie dat $R \gg b$ moet gelden, met $R$ de straal van kromming van het gekromde deel.

    :::::{grid-center} 1 2 2 2

    ::::{grid-item-card} $R \cancel{ \gg} b$

    ```{figure} ./instructie_data/rondingen_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    ::::

    ::::{grid-item-card} $R \gg b$

    ```{figure} ./instructie_data/rondingen_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    ::::
    :::::

    ::::::

-   Daar waar delen bij elkaar komen of van breedte veranderen is het schuifspanningsmodel ook problematisch. Uit elasticiteitstheorie blijkt namelijk dat daar de schuifspanningen niet meer evenredig verdeeld zijn.

    ::::::{assumption}
    Het schuifspanningsmodel is daarom niet geldig in de buurt van (plotselinge) overgangen in breedte van de doorsnede:

    ```{figure} ./instructie_data/bsprong.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    ::::::

## Implicaties voor niet-rechthoekige dikwandige doorsneden

Naast de beperkingen, gelden er een aantal implicaties:

(richtingen)=
-   Waar voor een rechthoekige doorsnede een parabolisch verband werd gevonden in de richting van de dwarskracht, vertaalt dat zich voor andere dikwandige constructies in een parabolisch verband over delen die in dezelfde richting lopen als de dwarskracht. In doorsnededelen loodrecht op de richting van de dwarskracht geldt juist dat de schuifspanningen linear verloopt.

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

    Voor diagonale gedeeltes blijkt ook een parabolisch verloop te gelden.

-   Aangezien de schuifspanningsverdeling niet meer zo simpel is, ligt het maximum van de schuifspanningen niet altijd meer bij het normaalkrachtencentrum. Bij het normaalkrachtencentrum is het statisch moment nog wel het grootst, die lineair schaalt met de grootte schuifspanning. Maar bij een smaller deel van de doorsnede kan de schuifspanningen alsnog groter worden, die invers schaalt met de grootte van de schuifspanning.

    ::::::{grid-center}

    :::::{grid-item-card} Maximum bij normaalkrachtencentrum 
    :columns: auto
    ```{figure} ./instructie_data/maximum_NC.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    :::::

    :::::{grid-item-card} Maximum niet bij normaalkrachtencentrum
    :columns: auto
    

    ```{figure} ./instructie_data/maximum_niet_NC.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    :::::

    ::::::

-   Soms is het nodig om door meerdere delen van de doorsnede heen te gaan om een afschuivend deel te creëren. Een enkele snede is dan niet genoeg omdat de delen dan nog steeds met elkaar zijn verbonden:

    :::::{grid-center}

    ::::{grid-item-card} Enkele snede niet genoeg
    :columns: auto

    ```{figure} ./instructie_data/delen_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    Dubbele snede is hier vereist:

    ```{figure} ./instructie_data/delen_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::

    ::::{grid-item-card} Enkele snede genoeg
    :columns: auto

    ```{figure} ./instructie_data/delen_3.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```

    Aangezien er met één snede twee  
    afschuivende delen ontstaan.
    ::::

    :::::
    
    Bij een meervourdige snede moet de aanname van $\sigma_{zx} \left(x, y \right) = \sigma_{zx,\rm{gem}}$ nog wel blijven gelden. Dat houdt in ieder geval in dat deze altijd symmetrisch (ten opzichte van de symmetrische belastingsituatie) moet zijn, maar ook dat voor complexere doorsnedes een afschuivend deel niet altijd mogelijk is.

    :::::{grid-center}
    
    ::::{grid-item-card} Correcte symmetrische snede
    :columns: auto

    ```{figure} ./instructie_data/delen_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::

    ::::{grid-item-card} Verkeerde asymmetrische snede
    :columns: auto

    ```{figure} ./instructie_data/delen_4.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::

    ::::{grid-item-card} Geen snede mogelijk
    :columns: auto

    ```{figure} ./instructie_data/delen_5.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```
    ::::

    :::::

-   Geknikt afschuifvlakken zijn ook toegestaan:

    ```{figure} ./instructie_data/geknikt.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear
    ```


-   In theorie zouden ook niet-vlakke afschuifvlakken kunnen worden genomen, maar dat vereist kennis uit de elasticiteitstheorie om evenredige verdelingen te kunnen garanderen:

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

    Daarom beperken we ons tot vlakke afschuifvlakken en kunnen we het schuifspanningsmodel dus niet op alle doorsnedes toepassen.
