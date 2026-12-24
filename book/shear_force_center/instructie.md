# Instructie

Tot nu toe hebben we enkel gerekend aan buigende momenten. Echter, op en in sommige constructies komen ook wringende momenten voor. Waar buigende momenten om de lokale $y$- of $z$-as werken en zorgen voor verplaatsingen in de $z$ ($M_z$) en $y$ ($M_y$) richting, werken wringende momenten om de $x$-as van de doorsnede en zorgen voor rotaties om de $x$-as ($M_{\rm{t}}$, met de $\rm{t}$ van 'torsion'). Deze rotaties om de $x$-as noemen we verwringing:

```{figure} ./instructie_data/torsion.png
:bib: shear_force_center
:show: author, license, copyright, source, date
:placement: caption
:name: torsional_displacement
:class: dark-light
:width: 400px
```

Voordat we gaan kijken naar het zogenaamde 'dwarskrachtencentrum', maken we eerst een overzicht van welke vervormingen kunnen plaatsvinden in een doorsnede bij belasting in $x$-richting en $z$-richting.

::::::{grid-center} 1

:::::{grid-item-card} Vervormingen en spanningen door belasting in $x$-richting

Voor een willekeurige belasting in $x$-richting kunnen we de volgende vervormingen onderscheiden:

::::{grid-center}

:::{grid-item-card} Extensie $\varepsilon$
:columns: auto

```{figure} ./instructie_data/rek.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
:name: rek
```

:::

:::{grid-item-card} Kromming $\kappa_z$
:columns: auto

```{figure} ./instructie_data/kromming.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
:name: kromming
```

:::

::::

Er kan ook nog kromming in de $y$-richting optreden, maar die richting houden we voor deze vergelijking even buiten beschouwing.

:::::

:::::{grid-item-card} Vervormingen en spanningen door belasting in $z$-richting

Voor een willekeurige belasting in $z$-richting kunnen we de volgende vervormingen onderscheiden:

::::{grid-center}

:::{grid-item-card} Afschuiving $\gamma_z$
:columns: auto
```{figure} ./instructie_data/gamma_z.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
:name: gamma_z
```

Deze vervorming wordt  
meestal verwaarloosd.
:::

:::{grid-item-card} Verwringing $\chi$
:columns: auto

```{figure} ./instructie_data/gamma_t.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
:name: gamma_t
```

:::

:::{grid-item-card} Kromming $\kappa_z$
:columns: auto

```{figure} ./instructie_data/kromming.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
:name: kromming_2
```

:::
::::

:::::
::::::

De vervormingen in de $z$-richting kunnen zichtbaar gemaakt worden in een experiment waarbij we balkjes die slechts in één richting symmetrisch als uitkragend ligger belasten met een kracht op het uiteinde:

```{figure} ./instructie_data/C5-A1.jpg
:bib: shear_force_center
:show: author, license, copyright, source, date
:placement: caption
:class: dark-light
:width: 400px
:name: shear_center_fig_1
```

Uit dat experiment blijkt echter iets bijzonders, er is een punt waar:

::::::{grid-center} 1 2 2 2
:::::{grid-item}
-   We de dwarskracht kunnen laten aangrijpen op een punt zodat deze geen verwringing veroorzaakt. In onderstaande figuur wordt de doorsnede belast met treedt er alleen kromming op omdat het uiteinde van het balkje alleen verticaal zakt:
    ```{figure} ./instructie_data/C5-A2b-300x262.jpeg
    :bib: shear_force_center
    :show: author, license, copyright, source, date
    :placement: caption
    :name: shear_center_fig_2
    :class: dark-light
    ```
:::::
:::::{grid-item}
-   Als we ook een wringend moment introduceren er geen extra kromming optreedt. In onderstaande figuur wordt de doorsnede belast met wringend moment en een gelijke dwarskracht, waarbij zowel de kromming als de verwringing zichtbaar zijn. De verwringing is zichtbaar aan de verdraaiing van de doorsnede. Echter treedt echter geen extra kromming op ten opzichte van de situatie met alleen de dwarskracht:
    ```{figure} ./instructie_data/C5-A2c.jpg
    :bib: shear_force_center
    :show: author, license, copyright, source, date
    :placement: caption
    :class: dark-light
    ```
:::::
::::::

Dat punt is het dwarskrachtencentrum, welke we in deze instructie gaan afleiden. We zullen dat eerst doen voor algemene doorsnedes waarbij we een vergelijkbare afleiding proberen te volgen als met het normaalkrachtencentrum met behulp van de constitutieve relaties. We zullen zien dat die afleiding niet werkt. Vervolgens volgen we de afleiding voor doorsnedes waar het schuifspanningsprofiel wel volledig kunnen modelleren.

## Model dwarskrachtencentrum op basis van constitutieve relaties

We beginnen dus met het model op basis van de constituties relaties, die het verband leggen tussen snedekrachten en vervormingen op doorsnedeniveau. We maken hier een vergelijking tussen de vervormingen bij belasting in $x$-richting (waarvoor de relaties bekend zijn) en $z$-richting (waarvoor de relaties nog niet bekend zijn). We zullen zien dat er een groot verschil is tussen deze twee situaties.

::::::{grid-center} 1 2 2 2

:::::{grid-item-card} Relatie tussen snedekrachten en vervormingen bij belasting in $x$-richting
:columns: 12 12 6 6

De relatie tussen snedekrachten tussen normaalkracht, moment, rek en kromming kan voor een willekeurige referentiepunt worden uitgedrukt:

```{figure-start} ./instructie_data/N_willekeurig.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
- $\bar{M}_{\bar{z}} = ES_{\bar{z}} \bar{\varepsilon} + EI_{\bar{zz}} \kappa_{\bar{z}}$
- $\bar{N} = EA \bar{\varepsilon} + ES_{\bar{z}} \kappa_{\bar{z}}$
```{figure-end}
```

:::{note}
De vervormingen zijn niet getoond in dit figuur, maar beide vervormingen zijn gelijktijdig: [rek](#rek) en [kromming](#kromming).
:::

We kunnen met de relatie $z_{\rm{N.C.}} = \cfrac{S_z}{A}$ het punt vinden waarop $S_z = 0$. Als we dat punt (het normaalkrachtencentrum) als referentiepunt nemen, zijn de twee snedekrachten en de vervormingen ongekoppeld:

::::{grid-center}

:::{grid-item}
:columns: auto

```{figure-start} ./instructie_data/N_NC_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
$M_z = \cancel{ES_z \varepsilon} + EI_{zz} \kappa_z$
```{figure-end}
```

:::
:::{grid-item}
:columns: auto

```{figure-start} ./instructie_data/N_NC_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
$N = EA \varepsilon + \cancel{ES_z \kappa_z}$
```{figure-end}
```

:::
::::

Het normaalkrachtencentrum is dus een handig punt om ons referentiepunt te maken:

- We laten hier de normaalkracht aangrijpen zodat deze geen kromming en daarmee ook extra buigende momenten veroorzaakt.
- We rekenen het buigend moment uit ten opzichte van dit punt zodat deze geen rek veroorzaakt en daarmee ook geen extra normaalkracht.

:::::

:::::{grid-item-card} Niet-bestaande relatie tussen snedekrachten en vervormingen bij belasting in $z$-richting
:columns: 12 12 6 6

Een zelfde aanpak zouden we kunnen proberen voor om een relatie te vinden tussen dwarskracht, wringend moment, afschuifrekken, verwringing en kromming voor een willekeurig referentiepunt. Echter, het is wiskundig niet mogelijk om dit verband op te lossen voor een willekeurige doorsnede:

```{figure-start} ./instructie_data/V_willekeurig.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
- $V_{\bar{z}} = ... \gamma_{\bar{z}} + ...  \bar{\chi} + ...  \kappa_{\bar{z}}$
- $\bar{M}_{\rm{t}} = ... \gamma_{\bar{z}} + ... \bar{\chi} + ... \kappa_{\bar{z}}$
```{figure-end}
```

:::{note}
Wederom zijn de vervormingen zijn niet getoond in dit figuur, maar alle vervormingen treden gelijktijdig: [verwringing](#gamma_t) en [kromming](#kromming_2), waarbij [afschuiving](#gamma_z) wordt verwaarloosd.
:::

**Áls** het verband wel zou bestaan zouden we we dezelfde logica kunnen toepassen op een punt te vinden waarop geldt $... \gamma + ...  \chi = 0$ én $...  \chi + ... \kappa_z = 0$. Bij dat punt (het dwarskrachtencentrum) zouden de snedekrachten en vervormingen ongekoppeld zijn:

::::{grid-center}

:::{grid-item}
:columns: auto

```{figure-start} ./instructie_data/V_DC_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
$M_{\rm{t}} = \cancel{...  \gamma} + ... \chi + \cancel{...  \kappa_z}$
```{figure-end}
```

:::

:::{grid-item}
:columns: auto

```{figure-start} ./instructie_data/V_DC_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```
$V_z = \cancel{... \gamma + ... \chi} + ...  \kappa_z$
```{figure-end}
```

:::
::::

Op basis van onze wiskundige relaties kunnen we dus **niet** bewijzen dat er een punt is waar de snedekrachten in $z$-richting en de vervormingen ongekoppeld zijn. **Als** dat wel gelukt was hadden we met het dwarskrachtencentrumeen nieuw referentiepunt:

- We hadden hier de dwarskracht kunnen laten aangrijpen zodat deze geen verwringing en daarmee ook geen extra wringende momenten zou veroorzaken.
- We hadden het wringende moment ten opzichte van dit punt kunnen uitrekenen zodat deze geen kromming veroorzaakt en daarmee ook geen extra dwarskracht.

:::::
::::::

Wiskundig kunnen we dit probleem dus niet oplossen. 

## Model dwarskrachtencentrum op basis van resultantes

Als alternatief model kunnen we kijken naar doorsnedes waarvan het volledige schuifspanningsprofiel bekend is. We hebben eerder gezien dat ons schuifspanningsmodel voor schuifspanningen ten gevolge van buiging aan veel eisen moet voldoen. Als dat het geval is hebben we een relatie tussen snedekrachten $V_z$ en spanningen $\tau$. 

:::::::{grid-center} 1 2 2 2

::::::{grid-item-card} Normaalkrachtencentrum als resultante normaalspanningen

Als we de normaalspanningen ten gevolge van enkel een willekeurige normaalkracht uitrekenen $\left( \text{ met } \cfrac{N}{A} \right)$ krijgen we een herkenbare verdeling.

```{figure} ./instructie_data/NC_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

Van deze uniforme verdeling van normaalspanningen weten we dat daar geen buigend moment aanwezig is.

Het normaalkrachtencentrum kunnen we dan ook vinden door de ligging van de resultante van de normaalspanningen te bepalen. De definitie van het normaalkrachtencentrum was namelijk: Het punt waar de normaalkracht aangrijpt (de resultante van de normaalspanningen) zonder dat dat extra buigende momenten veroorzaakt. Dus andersom geldt dan ook: als we een spanningsprofiel nemen wat past bij de situatie zonder buigend moment, is de resultante van die spanningen het normaalkrachtencentrum:

```{figure} ./instructie_data/NC_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

De normaalkracht heeft een aangrijpingspunt in de doorsnede: op een ander punt zou de normaalkracht een extra buigend moment veroorzaken. Daarom kan het normaalkrachtencentrum direct worden gevonden door de resultante van de normaalspanningen te bepalen.

::::::

::::::{grid-item-card} Dwarskrachtencentrum als resultante schuifspanningen

Op vergelijkbare wijze kunnen we het dwarskrachtencentrum vinden door de schuifspanningen ten gevolge van een willekeurige dwarskracht uit te rekenen $\left( \text{ met } \cfrac{\left|V_z S_z^{\left(\rm{a}\right)}\right|}{b I_{zz}} \right)$, daarmee krijgen we een herkenbare verdeling:

```{figure} ./instructie_data/DC_1.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

Van deze verdeling weten we dat die hoort bij de situatie waarbij er geen verwringing optreedt.


Het dwarskrachtencentrum kunnen we dan ook vinden door de ligging van de resultante van de schuifspanningen te bepalen. De definitie van het dwarskrachtencentrum was namelijk: Het punt waar de dwarskracht aangrijpt (de resultante van de schuifspanningen) zonder dat dat extra wringende momenten veroorzaakt. Dus andersom geldt dan ook: als we een spanningsprofiel nemen wat past bij de situatie zonder wringend moment, is de resultante van die spanningen het dwarskrachtencentrum:

```{figure} ./instructie_data/DC_2.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

Er is echter nog wel een probleem. De dwarskracht heeft namelijk geen aangrijpingspunt in de doorsnede maar enkel een werklijn: als de dwarskracht op ander punt zou aangrijpen over dezelfde werklijn is het schuifspanningsprofiel exact hetzelfde. Op basis van een enkele dwarskracht kan daarom ook alleen maar een werklijn van de resultante van de schijfspanningen gevonden worden. Voor het daadwerkelijke dwarskrachtencentrum kan een willekeurige dwarskracht gebruikt worden met een andere richting, leidend tot een nieuwe werklijn van de resultante van de bijbehorende schuifspanningen. Het snijpunt van de twee werklijnen is dan het dwarskrachtencentrum:

```{figure} ./instructie_data/DC_3.svg
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
```

::::::
:::::::

Ons model op basis van resultantes heeft een grote beperking: We kunnen het model enkel toepassen op doorsnedes waarbij het volledige schuifspanningsprofiel bekend is, anders kunnen we de resultante niet bepalen. Gelukkig is het in het geval van symmetrie niet nodig het volledige schuifspanningprofiel te bepalen:

-   Voor volledig symmetrische doorsnedes moet het dwarskrachtencentrum in het midden ligt, anders krijgen we een asymmetrisch dwarskrachtencentrum voor een symmetrische doorsnede:

    ::::{grid-center}

    :::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/DC_rond_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
    ```

    :::

    :::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/DC_rond_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
    ```

    :::
    ::::

-   Voor doorsnedes die slechts in één richting symmetrisch zijn ligt het dwarskrachtencentrum op de symmetrieas. Voor de andere richting moet de locatie nog steeds bepaald worden met het model op basis van resultantes, als dat mogelijk is.

    ::::{grid-center}

    :::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/DC_symmetrie_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
    ```

    :::

    :::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/DC_symmetrie_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
    ```

    :::
    ::::

Daarnaast zijn er nog een aantal implicaties van dit model:

-   Waar bij het normaalkrachtencentrum de waarde van de spanning wegvalt uit de locatie van de resultante is dat voor schuifspanningen niet het geval.

    Voor normaalspanningen geldt dat de ligging van de resultante volgt uit $z_{\rm{resultante}} = \cfrac{\int_A \sigma z \, dA}{\int_A \sigma \, dA}$ en $y_{\rm{resultante}} = \cfrac{\int_A \sigma y \, dA}{\int_A \sigma \, dA}$. Voor een uniforme spanning valt de $\sigma$ uit de integraal en kan weggestreept worden, dat geeft: $\cfrac{S_z}{A}$ en $\cfrac{S_y}{A}$.

    De werklijn van de resultante van de schuifspanningen ten gevolge van een verticale dwarskracht volgt uit  $y_{\rm{resultante}} = \cfrac{\int_A \tau\left(y,z\right) y  \, dA}{\int_A \tau \left(y,z\right) \, dA}$. Omdat de spanning niet uniform verdeeld is is dat niet zomaar te versimpelen tot iets als $\cfrac{S_y}{A}$. Daarom blijft het berekenen van het dwarskrachtencentrum altijd meer werk dan het berekenen van het normaalkrachtencentrum.

-   Voor simpele dunwandige doorsnedes bestaand uit slechts twee rechte randen kan het dwarskrachtencentrum direct gevonden worden. De schuifspanningen lopen namelijk voor elke willekeurige belastingsituatie in de richting van de wanden. De werklijnen van de resultante van deze schuifspanningen lopen dus ook in de richting van de wanden, waarvan het snijpunt direct vast staat.

    ::::{grid-center}

    :::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/dunwandig_DC_1.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
    ```

    :::

    :::{grid-item}
    :columns: auto

    ```{figure} ./instructie_data/dunwandig_DC_2.svg
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/shear_force_center_2
    ```

    :::
    ::::

### Stappenplan

Nu we het model vasgesteld hebben, kunnen we de volgende aanpak beschrijven voor het bepalen van het dwarskrachtencentrum.

::::::{stappenplan}

1. Identificeer de symmetrieassen van de doorsnede.
2. Voor elke richting die geen symmetrieas heeft:

   {style=lower-roman}
   1. Bepaal voor een willekeurige snedekracht in die richting het schuifspanningsverloop in de doorsnede ten gevolge van enkel buiging.
   2. Bepaal de werklijn van de resultante van deze schuifspanningen.

3. Het dwarskrachtencentrum is het snijpunt van deze werklijn met de symmetrieas (indien aanwezig) of de werklijn in de andere richting.

::::::

