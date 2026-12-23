# Instructie

Voor dunwandige doorsneden geldt exact hetzelfde model als voor dikwandige doorsneden. Echter, voor dunwandige doorsneden geldt dat de wanddikte klein is ten opzichte van de andere afmetingen van de doorsnede, waarmee dus direct wordt voldaan aan de eis van $h \gg b$ of $R \gg b$. Dit heeft een belangrijke implicatie: het schuifspanningsmodel is overal geldig in de doorsnede, zelfs tot dicht bij de overgang:

::::::{grid-center}

:::::{grid-item-card} Knooppunt dikwandige doorsnede
:columns: auto
```{figure} ./instructie_data/knooppunt_dikwandig.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::::

:::::{grid-item-card} Knooppunt dunwandige doorsnede
:columns: auto

```{figure} ./instructie_data/knooppunt_dunwandig.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::::

::::::


Omdat we daarmee de schuifspanning overal in de doorsnede kunnen bepalen, kunnen we de schuifspanning ook interpreteren als stroom door de doorsnede: die stroom begint ergens met een waarde van $0$, splitst en komt samen in knooppunten, komt ergens tot een maximum en eindigt weer met een waarde van $0$. Daarmee zijn de richtingen van de schuifspanningen in de hele doorsnede direct aan elkaar gekoppeld: de hele stroming kan omdraaien, maar dan draaien alle schuifspanningen mee om. De resultante kan dan meestal visueel uit het verloop worden gehaald.

::::::{grid-center} 1 2 2 2

:::::{grid-item-card} Stroming met resultante omlaag

::::{grid-center}
:::{grid-item}
:columns: auto

```{figure} ./instructie_data/overal_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```
:::

:::{grid-item}
:columns: auto

```{figure} ./instructie_data/overal_3.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::
::::

:::::

:::::{grid-item-card} Stroming met resultante omhoog

::::{grid-center}
:::{grid-item}
:columns: auto

```{figure} ./instructie_data/overal_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::

:::{grid-item}
:columns: auto

```{figure} ./instructie_data/overal_4.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::
::::
:::::
::::::

Daarnaast heeft de eis dat het afschuifvlak loodrecht op de randen staat tot gevolg dat de schuifspanningen altijd in de richting van de wand lopen. Er is namelijk geen dikte van de wand waarover de schuifspanningen van richting kunnen veranderen:

::::::{grid-center} 1 2 2 2

:::::{grid-item-card} Schuifspanningen in de richting van de wand

```{figure} ./instructie_data/dunwandig.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
```

:::::

:::::{grid-item-card} Schuifspanningen niet in de richting van de wand

````{figure} ./instructie_data/dikwandig.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_dunwandig
````

:::{note}
Deze schuifspanningsverdeling kan niet met ons schuifspanningsmodel worden gevonden maar moet met een andere methode worden bepaald.
:::

:::::
::::::