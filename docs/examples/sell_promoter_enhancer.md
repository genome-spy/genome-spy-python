:::{admonition} Data use and provenance
:class: note

The example uses hg19 GM12878 DpnII Hi-C data from Rao et al. and the Aiden lab
([GEO GSE63525](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE63525)).
The [dataset recipe](https://github.com/genome-spy/genomespy-dataset-recipes/tree/main/recipes/geo-gm12878-dpnii-hic)
rebuilds the Juicer file with intrachromosomal contacts and recalculated
normalization. Loop positions are from the GM12878 HiCCUPS loop lists, histone
signals are from [ENCODE/Broad via UCSC](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/encodeDCC/wgEncodeBroadHistone/),
and gene spans are from [hg19 RefSeq](https://genome.ucsc.edu/cgi-bin/hgTrackUi?db=hg19&g=ncbiRefSeq).
:::

## What to notice

Click **SELL** to keep both contact guides visible. The left guide reaches the
distal enhancer, near an H3K4me1 signal. The right guide reaches the promoter,
near an H3K4me3 peak. Hover over the other contacts to compare their anchors.
Click away to clear the selection.

Pan or zoom to explore the region. The label on the map gives the loaded bin
size. This DpnII map has lower coverage than the pooled map in
[Rao et al. (2014), Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5635824/#F5),
so the annotated contacts can be hard to distinguish from adjacent bins.

## Python implementation

Python provides three annotated contacts and a small set of gene intervals.
GenomeSpy streams Hi-C and BigWig data in the browser as the genomic viewport
changes. A triangular projection aligns the raster with the annotation layers
and shares the genomic scale with the histone and gene tracks below.

See the [official GenomeSpy example](https://genomespy.app/docs/examples/genomic-data/sell-promoter-enhancer/)
for the contact map and its supporting data.
