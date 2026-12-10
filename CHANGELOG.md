# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Support Scanpy 1.13 on Python 3.13 and newer.
- Add Python gallery examples for MERFISH spatial transcriptomics, ChromHMM
  and Epilogos at Gata4, and the SELL promoter–enhancer Hi-C contact.

## [0.11.0] - 2026-12-09

### Added

- Generated Python support for raster marks, HiGlass and Juicer Hi-C sources,
  expression-controlled view visibility, and the `joinaggregate`, `publish`,
  and categorical coverage transforms.
- Add a torus gallery example and examples of linked legend interactions.

### Changed

- Upgrade the bundled GenomeSpy Core, controls, Inspector, and schema to
  [1.4.0](https://github.com/genome-spy/genome-spy/releases/tag/v1.4.0).
  The browser runtime now uses columnar dataflow.

### Fixed

- Preserve nested setters when the upstream schema shares definitions across
  branches, and honor optional arguments in generated expression helpers.
- Build the Scanpy UMAP guide from verified EMBL-EBI archive files when
  preparing documentation on a fresh checkout.

### Removed

- Remove the generated `FacetIndex` helper, following Core's removal of the
  internal `facetIndex` encoding.

## [0.10.0] - 2026-11-05

### Added

- Linked hover across multipanel Scanpy embeddings, enabled by default.
  Set `linked_hover=False` to keep independent tooltips.
- Native legend selections across embedding panels and linked expression
  summaries. Legends and brushes now update the same selected cells.
- Optional `legend_controls=True` for embedding grids: choose one gene colorbar
  and show or hide observation legends without clearing their selections.
- Native white outlines on PAGA edges and interactive legends for tracks,
  profiles, simulations and expression annotations.

### Changed

- Use native categorical axes and dendrogram layout where compatible, while
  preserving index axes for adaptive trees and repeated labels.
- Make unselected embedding points fainter and give the linked expression
  example a pale midpoint at zero.

### Fixed

- Dim point outlines and missing-value layers together with their foreground.
- Keep composition bars inside their category bands and profile heatmap labels
  inside their available space.
- Release off-screen documentation charts and recreate them on return, limiting
  simultaneous WebGL contexts on phones and long pages.
- Rebuild notebook chart specifications when their Python rendering code changes.
- Preserve legend appearance and hidden range readouts when controls are enabled,
  and use automatic parameter names to avoid collisions with brushes.

## [0.9.0] - 2026-11-04

### Added

- Generated authoring support for Figwig lazy sources, branch and values
  transforms, category and legend selections, categorical scale grouping and
  zooming, dendrogram domain outputs, and rule fills and borders.
- Automatically expose generated schema classes through the public Python API
  while preserving existing chart, data, channel and parameter builders.

### Changed

- Upgrade bundled GenomeSpy Core, controls, Inspector and schema to 1.3.0.
- Derive inline union setters, generic schema names and selection helper options
  from the upstream schema, without handwritten additions for individual features.
- Follow Core 1.3.0's zero-valued rows for empty ungrouped aggregates and its
  expanded selection projection grammar.

### Fixed

- Adopt released fixes for shared point hover, categorical-domain updates and
  vertical multi-column legend layout.
- Preserve nested transform lists when authoring branch transforms and nested
  container unions in generated type annotations.

### Performance

- Reuse checked schema setup across serializations while validating every new
  instance. Changed or replaced custom schemas are checked again, and cache size
  is bounded. This avoids repeated schema setup in composed charts and releases.

## [0.8.1] - 2026-11-03

### Fixed

- Make the clustered heatmap example self-sizing in notebooks through its own
  authored panel heights, with room for guides and legends. Preserve native
  plot and container sizing for other charts without a global notebook height.

## [0.8.0] - 2026-10-29

### Added

- Optional Scanpy plotting integration through
  `import genome_spy.integrations.scanpy as gsc`, preserving supported plotting
  names and arguments while Scanpy continues to own analysis.
- Interactive embeddings, PCA diagnostics, dotplots, matrixplots, heatmaps,
  clustermaps, expression tracks, ranked-gene summaries, quality checks,
  time-series, DPT and PAGA plots. Unsupported plots and options fail explicitly.
- `EmbeddingSummary` for linked cell selections, expression summaries,
  histograms and marker tracks, with optional cell counts and selection retrieval
  in Python.
- Scanpy guides with live examples, downloadable notebooks, installation and
  export instructions, and documented coverage limits.

### Changed

- Support Scanpy >=1.11.5,<1.13, tested with 1.11.5 and 1.12.4, while keeping
  the reference environment pinned independently.

### Fixed

- Follow Scanpy 1.12's swapped-dotplot scaling and report its unavailable
  automatic PAGA tree layouts without substituting another layout.

## [0.7.0] - 2026-10-20

### Added

- Typed facet and surround compositions, dendrogram transforms, secondary-offset
  channels, and the remaining schema and expression additions from GenomeSpy 1.2.0.
- Discoverable named field arguments on encoding constructors and named setters
  for inline schema objects, with automatic public exports for generated channels.
- A DepMap clustered heatmap gallery example adapted from the official GenomeSpy
  surround specification.

### Changed

- Upgrade the bundled GenomeSpy Core, controls, Inspector, and schema to 1.2.0.
- Use surround layouts in the PISA interaction matrix, UpSet mutations, PBMC
  marker matrix, and PBMC cell heatmap examples.
- Use named Python arguments and schema objects throughout gallery configuration,
  and Python expression objects in the updated surround examples.

### Fixed

- Keep chart colors aligned with the documentation's selected light or dark theme.
- Serialize named channel objects in shared surround-side encodings.
- Preserve secondary-offset field and expression types according to the schema.
- Support named resolution settings on unit charts and omit forbidden schema
  properties from generated signatures.
- Avoid redundant validation of nested schema objects when validation is explicitly
  disabled, while retaining default validation checks.

## [0.6.0] - 2026-10-01

### Added

- Add the prepared `airway_review` dataset for gene-review examples.

### Changed

- Upgrade GenomeSpy Core, controls, and Inspector to 1.0.0 and regenerate
  the Python schema API, including configurable `displace2d` animation half-life.
- Extend the sequence-editing notebook to support multi-base edits across the
  displayed locus.
- Improve interaction and PISA documentation, gallery expressions, and README
  animations.

### Fixed

- Expose selection predicate classes through `gs` and support typed endpoint
  projection setters, avoiding raw dictionaries in composed conditions.
- Restrict sequence-logo and alignment-logo zoom to the position axis and share
  one bottom alignment axis.
- Render the ASCAT fitting example title as literal text.

## [0.5.0] - 2026-09-25

### Added

- Compose selection conditions in `gs.when()` with `and`, `or`, and `not`,
  endpoint projections, and named predicate references. Nested selection
  handles retain their empty-selection behavior.
- Add PISA squid and interaction-matrix gallery examples adapted from the
  official GenomeSpy specifications, with endpoint brushing, conditional link
  highlighting, and zoom-dependent cell labels.

### Changed

- Use browser-side `displace2d` label placement in the airway volcano and MA
  gallery plots, with denser gene annotations and adaptive leader lines.

- Reorganize the gallery into 13 categories, separating regulatory model
  interpretation, read alignments and RNA splicing, sequences and alignments,
  and interaction examples from the broader browser, annotation, and basic groups.
- Upgrade GenomeSpy Core, controls, and Inspector from 0.88.1 to 0.89.0.
  Regenerate support for 2D displacement, bidirectional arrows, debounced
  expression parameters and transforms, composed selection predicates, and
  `tickStep` expressions.
- Upstream interval brushes now use half-open boundaries. View-level scale
  declarations require explicit `axes` settings to create axes when no
  positional encoding supplies them.

### Fixed

- Preserve explicitly wrapped `ExprParameter` declarations after upstream
  split expression parameters into plain, transitioned, and debounced variants.
- Refresh the bundled runtime build for the relocated upstream font license.

## [0.4.0] - 2026-09-18

### Added

- Experimental Python access to the live GenomeSpy embed API: read and update
  parameters, subscribe to selections, clear selections, replace named datasets,
  and access parameters inside named views.
- Live web demos and matching notebooks for genomic interval annotation with
  BED export, brush and point gene selection with CSV export, and nucleotide
  editing against a reference sequence with FASTA export. Examples include
  their Python chart specifications and interaction hooks.
- `inline=True` for HTML and notebook rendering with bundled, version-matched
  GenomeSpy JavaScript. Remote data and other external assets still require
  network access.
- An RNF7 ONT direct-RNA browser with paired coverage, individual read
  alignments, and published m6A predictions, plus an adaptive DynSeq example
  that transitions between sequence letters and bars as users zoom.
- Additional gallery examples for BAM coverage and pileups, heatmaps, t-SNE,
  basic marks, and coordinated interactions.

### Changed

- Upgrade GenomeSpy Core, controls, and Inspector from 0.87.0 to 0.88.1 and
  regenerate the Python API, including conditional draw ordering and reactive
  zoom expressions.
- Simplify the embed guide and improve gallery navigation. Gene-selection
  workflows support zooming with points that grow as users zoom in.

### Fixed

- Preserve conditional order encodings when chaining fluent setters and omit
  unsupported sorting from the order-channel API.
- Correct dataset provenance and attribution, and include source-specific data
  and borrowed-code license notices in packages and documentation.
- Fix embed attachment docstring formatting that caused clean documentation
  builds to fail when warnings were treated as errors.

## [0.3.0] - 2026-09-09

### Changed

- **Dataset format change:** `p53_sequence_comparison` now contains 34 protein
  sequences aligned with MAFFT L-INS-i, replacing the unaligned JSON tables.
  Load the aligned FASTA with
  `load_dataset("p53_sequence_comparison", as_format="text")`; code expecting
  the previous mapping of prepared tables must be updated.
- Updated the P53 gallery example to show the aligned sequences and calculate
  conservation, gap-free fractions, and sequence logos in GenomeSpy.
- Made the brush notebook build progressively from a simple p-value chart to
  linked tracks, and added an effect-size zero baseline in the notebook and gallery.

## [0.2.0] - 2026-09-09

### Added

- Python lists and tuples in `gs.expr()` for array expressions containing
  values, parameters, and calculations.
- A brush-linked notebook example with an Open in Colab link in the README.

### Changed

- Require AnyWidget 0.11.0 or newer to match the widget lifecycle API used for rendering.
- Simplified the contributing guide and added brief notebook troubleshooting advice.

### Fixed

- PIK3CA lollipop connectors now reach the protein track.
- Packaged datasets can be imported on Python 3.14.

## [0.1.0] - 2026-09-09

First public alpha release, targeting GenomeSpy Core 0.87.0.

### Added

- Declarative, schema-backed Python API for authoring GenomeSpy specifications.
- Altair-style marks, encodings, transforms, parameters, conditions, and chart
  composition.
- Genomics-native locus channels, genome assemblies, genomic data sources, and
  coordinated multi-view interactions.
- Specification validation and serialization to dictionaries, JSON, and
  standalone HTML.
- Interactive notebook rendering in Jupyter, VS Code, and Marimo through
  `anywidget`.
- Arrow transport and live named-dataset updates for pandas, Polars, and
  PyArrow tables.
- Per-render GenomeSpy controls and embed options, including image export and
  full-window display controls.
- Packaged example datasets, documentation, tutorials, and an interactive
  visualization gallery.

[0.11.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.10.0...v0.11.0
[0.8.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/genome-spy/genome-spy-python/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/genome-spy/genome-spy-python/releases/tag/v0.1.0
