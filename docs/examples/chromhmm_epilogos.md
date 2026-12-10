:::{admonition} Data use and provenance
:class: note

The example uses 66 mouse fetal ENCODE ChromHMM profiles across 12 tissues.
The ENCODE Consortium and Bing Ren laboratory generated the chromatin data.
Iros Barozzi and colleagues performed the ChromHMM analysis. UCSC distributes
the tracks and [defines the state codes](https://genome.ucsc.edu/cgi-bin/hgTrackUi?db=mm10&g=encode3RenChromHmm).
The [dataset recipe](https://github.com/genome-spy/genomespy-dataset-recipes/tree/main/recipes/encode-mouse-fetal-chromhmm-mm10)
documents the BigBed and genome-wide state counts. See [Gorkin et al. (2020)](https://www.nature.com/articles/s41586-020-2093-3#Fig2).
:::

## What to notice

At the dashed line marking the start of *Gata4-204*, the seven heart profiles
show an active promoter, while the forebrain and limb profiles show Polycomb
repression. Drag vertically to scroll through tissues, and hover over the
upper track to compare the local and genome-wide frequencies. Pan and zoom on
chromosome 14. The tracks display when the visible span is at most 1 Mb.

## Python implementation

Python defines the shared genomic scale and two tracks. GenomeSpy fetches
the visible BigBed window in the browser, counts overlapping states with
`categoricalCoverage`, and joins their genome-wide frequencies. Each state
contributes `p × log₂(p / q)` bits, where `p` is its local frequency and
`q` is its genome-wide frequency. The diverging stack places positive and
negative contributions on opposite sides of zero.

See the [official GenomeSpy example](https://genomespy.app/docs/examples/genomic-data/chromhmm-epilogos/)
for background on Epilogos S1.
