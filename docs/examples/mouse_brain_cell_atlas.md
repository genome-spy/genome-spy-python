:::{admonition} Data use and provenance
:class: note

The [Allen Brain Cell Atlas MERFISH dataset](https://alleninstitute.github.io/abc_atlas_access/descriptions/MERFISH-C57BL6J-638850.html)
supplies adult mouse coronal section C57BL6J-638850.38. The chart loads a
prepared Arrow table with expression UMAP coordinates computed from the 500
measured genes, tissue positions, and grouped anatomical annotations. See
[Yao et al. (2023)](https://doi.org/10.1038/s41586-023-06812-z) and the
[dataset recipe](https://github.com/genome-spy/genomespy-dataset-recipes/tree/d22235338ba6753c575c1d81eb4b793b8818b604/recipes/allen-dentate-gyrus-merfish/).
The data are licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
:::

## What to notice

Shift-drag in either scatterplot to highlight the same cells in both views.
Double-click a plot to clear its brush. Click the legend to filter by broad cell
group. The selection includes cells that match every active brush and the legend.

Hover over a subclass bar to locate those cells. The anatomical comparison
shows the share of selected cells in each region alongside the share for the full
section.

## Python implementation

Python defines the plots and selections. GenomeSpy loads the prepared Arrow
table in the browser. The brushes test their original coordinates in both
plots. A shared `branch` filters the selection and `publish` supplies the two
summaries. The anatomical chart looks up selected counts against the full
section, so regions with zero selected cells stay in the comparison.

See the [official GenomeSpy example](https://genomespy.app/docs/examples/generic/mouse-brain-cell-atlas/)
for more on linking embeddings and exploring the full brain.
