::::::{note}
:class: margin

Deze opgave kan in [ANS](https://ans.app/universities/1/courses/712445/assignments/1995360/go_to) gemaakt worden.

Als je nog geen toegang hebt tot deze toets, registreer je dan via [deze link](https://ans.app/accept/invitations/d2b1d4c9-7986-4fff-9112-9ebcabe0e1b7).

:::::: 

# COZ opgave 3.1

% https://ans.app/repo_questions/70282034/generator

Gegeven is de volgende constructie en doorsnede:

:::::{grid}
:class-container: center-grid

::::{grid-item}
:columns: auto

```{figure} ./COZ1_data/constructie.svg
:align: center
:number:
:figclass: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/COZ_schuif_1
```

::::
::::{grid-item}
:columns: auto

```{figure} ./COZ1_data/doorsnede.svg
:align: center
:number:
:figclass: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/COZ_schuif_1
```
::::
:::::

::::{admonition} Opgave
:class: exercise

Teken de schuifspanningsverdeling op een negatieve snede net links van $\rm{C}$.

::::



::::{admonition} Opgave
:class: exercise

Bepaal de maximale schuifspanning in de balk.

::::

% solution_start

::::{admonition} Uitwerking
:class: solution, dropdown

```{figure} ./COZ1_data/spanningen.svg
:align: center
:number:
:figclass: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/COZ_schuif_1
```
$$I_{zz} = \frac{1}{12} \cdot 120 \cdot 275^3 = 207.968.750 \text{ mm}^4$$

$$V = -29\frac{1}{3}\text{ kN} \approx -29,3334\text{ kN}$$

$$b = 120\text{ mm}$$

$$S_z^a = 120 \cdot 143,75 \cdot 68,75 = 1.134.375 \text{ mm}^3$$

$$\tau = \frac{V_z \cdot S_z^a}{b \cdot I_{zz}} = \frac{29.3334 \cdot 1.134.375}{120 \cdot 207.968.750} = 1,333\text{ MPa}$$
...

::::

% solution_end

