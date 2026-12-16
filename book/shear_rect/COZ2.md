::::::{note}
:class: margin

Deze opgave kan in [ANS](https://ans.app/universities/1/courses/712445/assignments/1995360/go_to) gemaakt worden.

Als je nog geen toegang hebt tot deze toets, registreer je dan via [deze link](https://ans.app/accept/invitations/d2b1d4c9-7986-4fff-9112-9ebcabe0e1b7).

::::::

# COZ opgave 3.2

% https://ans.app/repo_questions/70932392/generator

Gegeven is de volgende constructie en doorsnede:

:::::{grid}
:class-container: center-grid

::::{grid-item}
:columns: auto

```{figure} ./COZ2_data/constructie.svg
:align: center
:number:
:figclass: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/COZ_shear_rect
```

::::
::::{grid-item}
:columns: auto

```{figure} ./COZ2_data/doorsnede.svg
:align: center
:number:
:figclass: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/COZ_shear_rect
```
::::
:::::

::::{admonition} Opgave
:class: exercise

Bepaal de minimaal benodigde balkbreedte $b$ zodat de maximale schuifspanning in de balk niet groter is dan $0.6 \, \rm{MPa}$.

::::

% solution_start

::::{admonition} Uitwerking
:class: solution, dropdown

Oplegreacties:

- $A_{\rm{v}} = 13.5 \, \rm{kN} $ (↑)
- $B_{\rm{v}} = 40.5 \, \rm{kN} $ (↑)

De maximale spanning bevindt zich op de locatie met de maximale dwarskracht.
Om de maximale dwarskracht te bepalen, tekenen we een dwarskrachtenlijn.

```{figure} ./COZ2_data/Dwarskrachtenlijn.svg
:align: center
:number:
:figclass: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/COZ_shear_rect
```
De maximale dwarskracht blijkt gelijk te zijn aan:

$$V_m = 22.5 \, \rm{kN}$$

Er geldt als eis: 

$$\tau \le 0.6\, \rm{MPa}$$

Hieruit volgt: 

$$ \begin{align*}
\cfrac{\left|V_z \cdot \cancel{b} \cdot \frac{1}{2}h \cdot \frac{1}{4}h\right|}{\cancel{b} \cdot \frac{1}{12}bh^3} &\le 0.6 \\
\cfrac{V_z \cdot \frac{1}{8}h^2}{\frac{1}{12}bh^3} &\le 0.6 \\
\cfrac{3|V_z|}{2bh} &\le 0.6 \\
b &\ge \cfrac{3|V_z|}{2h \cdot 0.6} \\
b &\ge \frac{3 \cdot 22500}{2 \cdot 450 \cdot 0.6} \\
b &\ge 125 \, \rm{mm}
\end{align*} $$


::::

% solution_end

