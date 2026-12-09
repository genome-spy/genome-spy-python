"""Generated from the GenomeSpy JSON Schema. Do not edit by hand."""

from __future__ import annotations
from collections.abc import Sequence
from typing import Any, cast, Literal

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from genome_spy.chart import (
        ConcatChart,
        FacetChart,
        HConcatChart,
        ImportedView,
        LayerChart,
        MultiscaleChart,
        SurroundChart,
        TopLevelSpec,
        VConcatChart,
    )

from genome_spy.schema._typing import BuiltInThemeName_T
from genome_spy.schema._kwds import (
    AxesKwds,
    DynamicOpacityKwds,
    EncodingKwds,
    GenomeSpyConfigKwds,
    LegendsKwds,
    PaddingsKwds,
    ResolveKwds,
    ScalesKwds,
    SeparatorPropsKwds,
    SizeDefKwds,
    StepKwds,
    TitleKwds,
    ViewBackgroundKwds,
)
from genome_spy.schemapi import Undefined, UndefinedType
from genome_spy.schema import core


def layer(
    *charts: TopLevelSpec | ImportedView,
    aspectRatio: float | UndefinedType = Undefined,
    assembly: str | UndefinedType = Undefined,
    axes: AxesKwds | UndefinedType = Undefined,
    background: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseUrl: str | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    cursor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    data: Any | UndefinedType = Undefined,
    datasets: dict[str, Any] | UndefinedType = Undefined,
    description: str | Sequence[str] | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    encoding: core.Encoding | EncodingKwds | UndefinedType = Undefined,
    genome: core.UrlGenomeConfig
    | dict[str, Any]
    | core.InlineGenomeConfig
    | core.GenomeConfigBase
    | UndefinedType = Undefined,
    genomes: dict[str, Any] | UndefinedType = Undefined,
    height: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    legends: LegendsKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    opacity: float
    | core.DynamicOpacity
    | DynamicOpacityKwds
    | core.ExprRef
    | dict[str, Any]
    | UndefinedType = Undefined,
    overhang: core.OverhangConfig | dict[str, Any] | UndefinedType = Undefined,
    padding: core.Paddings | PaddingsKwds | float | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | UndefinedType = Undefined,
    projection: core.ViewProjection | dict[str, Any] | UndefinedType = Undefined,
    resolve: ResolveKwds | UndefinedType = Undefined,
    scales: ScalesKwds | UndefinedType = Undefined,
    templates: dict[str, Any] | UndefinedType = Undefined,
    theme: BuiltInThemeName_T
    | Sequence[BuiltInThemeName_T]
    | UndefinedType = Undefined,
    title: str | core.Title | TitleKwds | UndefinedType = Undefined,
    transform: Sequence[
        core.IndexDendrogramParams
        | dict[str, Any]
        | core.SiblingOrderedDendrogramParams
        | core.ExplicitlyOrderedDendrogramParams
        | core.AlignmentMismatchesParams
        | core.AggregateParams
        | core.CollectParams
        | core.ValuesParams
        | core.BranchParams
        | core.PublishParams
        | core.CoverageParams
        | core.CategoricalCoverageParams
        | core.CoordinateLookupParams
        | core.CrossParams
        | core.Displace1DParams
        | core.Displace2DParams
        | core.FlattenDelimitedParams
        | core.FormulaParams
        | core.LookupParams
        | core.ExprFilterParams
        | core.SelectionFilterParams
        | core.AxisLabelLayoutParams
        | core.FilterScoredLabelsParams
        | core.FlattenParams
        | core.FlattenCompressedExonsParams
        | core.FlattenCigarParams
        | core.FlattenSequenceParams
        | core.IdentifierParams
        | core.JoinAggregateParams
        | core.LinearizeGenomicCoordinateParams
        | core.MeasureTextParams
        | core.TruncateTextParams
        | core.PackLegendLabelsParams
        | core.MergeFacetsParams
        | core.PileupParams
        | core.ProjectFieldsParams
        | core.ProjectExcludeParams
        | core.RegexExtractParams
        | core.RegexFoldParams
        | core.SampleParams
        | core.SetIntersectionParams
        | core.StackParams
        | core.WindowParams
    ]
    | UndefinedType = Undefined,
    view: core.ViewBackground | ViewBackgroundKwds | UndefinedType = Undefined,
    viewportHeight: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    viewportWidth: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    width: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> LayerChart:
    """Return a layer composition of the given charts.

    Args:
        aspectRatio (float): Width divided by height of the plotting area. Set ``width`` and omit ``height`` to derive the height from the allocated width. A ratio of ``1`` produces a square. Guides and padding occupy their own space. Supported on standalone plots and plots nested only in concatenations. Use ``viewportHeight`` on the plot or a nested concat to scroll vertically. Omit ``viewportWidth`` on the plot and all enclosing concats. On an overlaid plot, set the ratio on the outer view.
        assembly (str): Default assembly for locus scales that do not define ``scale.assembly``. Can reference either a key in ``genomes`` or a built-in assembly name.
        axes (AxesKwds): Defines properties for axis resolutions used by this view subtree. When a positional scale is declared at the view level, an axis can be created explicitly by declaring the corresponding channel here. Use this when a composed view shares an axis across child views and the axis settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        background (str | ExprRef | dict[str, Any]): Background color of the canvas. Expressions use the root parameter scope and update the canvas and default export background when dependencies change. An expression resolving to ``null`` makes the canvas transparent; exports use white unless their background is explicitly set to ``null``.
        baseUrl (str): The base URL for relative URL data sources and URL imports. The base URLs are inherited in the view hierarchy unless overridden with this property. By default, the top-level view's base URL equals to the visualization specification's base URL.
        config (GenomeSpyConfig | GenomeSpyConfigKwds): Configures defaults for this view subtree. Properties in child views override properties inherited from ancestors.
        cursor (str | ExprRef | dict[str, Any]): Mouse cursor shown while the pointer is inside the view. The deepest matching cursor wins: mark cursor first, then the pointed view, then ancestor views outward toward the root. __Default value:__ browser default
        data (Any): Specifies a data source. If omitted, the data source is inherited from the parent view.
        datasets (dict[str, Any]): Named datasets available to this view and its descendants. A descendant declaration with the same name shadows this declaration. Declare named data here to establish reliable lexical scope and enable scoped runtime updates.
        description (str | Sequence[str]): A description of the view. Can be used for documentation. The description of the top-level view is shown in the toolbar of the GenomeSpy App.
        domainInert (bool): If true, this view and its descendants do not contribute to scale domains. Child views inherit this flag automatically. **Default value:** ``false``
        encoding (Encoding | EncodingKwds): Specifies how data are encoded using the visual channels.
        genome (UrlGenomeConfig | dict[str, Any] | InlineGenomeConfig | GenomeConfigBase): Schema-defined ``genome`` property.
        genomes (dict[str, Any]): Named genome assembly definitions. Each object key is the assembly name.
        height (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Height of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default value:** ``"container"``
        legends (LegendsKwds): Defines properties for legend resolutions used by this view subtree. Use this when a composed view shares a legend across child views and the legend settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        name (str): An explicit name used to address the view. It is recommended to keep names unique among siblings. In the App (where view state is bookmarkable), the name must be unique within its import scope for views with configurable visibility, etc.
        opacity (float | DynamicOpacity | DynamicOpacityKwds | ExprRef | dict[str, Any]): Opacity of the view and all its children. This can be: - a fixed number between ``0`` and ``1`` - an expression reference (``ExprRef``) - a ``DynamicOpacity`` definition for zoom-dependent opacity Dynamic opacity is useful for semantic zooming where layers are faded in and out as the user zooms. Example: ```json "opacity": { "unitsPerPixel": [100000, 40000], "values": [0, 1] } ``` In this example, the view fades in while zooming in from 100 000 to 40 000 units per pixel. __Default value:__ ``1.0``
        overhang (OverhangConfig | dict[str, Any]): Controls whether external overhang on each edge reserves layout space. Setting an edge to false lets axes, titles, legends, or custom view overhang overlap nearby content while remaining visible. **Default value:** all edges reserve overhang
        padding (Paddings | PaddingsKwds | float): Padding applied to the view. Accepts either a number representing pixels or an object specifying separate paddings for each edge. Examples: - ``padding: 10`` - ``padding: { top: 10, right: 20, bottom: 10, left: 20 }`` **Default value:** ``0``
        params (Sequence[PlainValueParameter | dict[str, Any] | TransitionedValueParameter | PlainExprParameter | TransitionedExprParameter | DebouncedExprParameter | PositionalIntervalSelectionParameter | GradientIntervalSelectionParameterColor | GradientIntervalSelectionParameterFill | GradientIntervalSelectionParameterStroke | RecordSelectionParameter | CategorySelectionParameterX | CategorySelectionParameterY | CategorySelectionParameterColor | CategorySelectionParameterFill | CategorySelectionParameterStroke | CategorySelectionParameterShape | RulerParameter]): Dynamic variables that parameterize a visualization.
        projection (ViewProjection | dict[str, Any]): Coordinate projection shared by the layers. A triangle projects matrix positions to a midpoint and signed separation on a fixed 45° track. Only x has an axis and supports navigation. Null keeps Cartesian coordinates.
        resolve (ResolveKwds): Specifies how scales, axes, and legends are resolved in the view hierarchy. If legend resolution is not configured explicitly, it follows the corresponding scale resolution.
        scales (ScalesKwds): Defines properties for scale resolutions used by this view subtree. A scale declaration does not create an axis; declare the corresponding ``axes`` property when an axis is needed without a positional encoding. Use this when a composed view shares a scale across child views and the scale settings, such as the visible domain, belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error. Expression references in these scale properties use this view's parameter scope and can access parameters declared here or on ancestors.
        templates (dict[str, Any]): Schema-defined ``templates`` property.
        theme (BuiltInThemeName_T | Sequence[BuiltInThemeName_T]): Selects built-in theme preset(s) for the whole visualization.
        title (str | Title | TitleKwds): View title.
        transform (Sequence[IndexDendrogramParams | dict[str, Any] | SiblingOrderedDendrogramParams | ExplicitlyOrderedDendrogramParams | AlignmentMismatchesParams | AggregateParams | CollectParams | ValuesParams | BranchParams | PublishParams | CoverageParams | CategoricalCoverageParams | CoordinateLookupParams | CrossParams | Displace1DParams | Displace2DParams | FlattenDelimitedParams | FormulaParams | LookupParams | ExprFilterParams | SelectionFilterParams | AxisLabelLayoutParams | FilterScoredLabelsParams | FlattenParams | FlattenCompressedExonsParams | FlattenCigarParams | FlattenSequenceParams | IdentifierParams | JoinAggregateParams | LinearizeGenomicCoordinateParams | MeasureTextParams | TruncateTextParams | PackLegendLabelsParams | MergeFacetsParams | PileupParams | ProjectFieldsParams | ProjectExcludeParams | RegexExtractParams | RegexFoldParams | SampleParams | SetIntersectionParams | StackParams | WindowParams]): An array of transformations applied to the data before visual encoding.
        view (ViewBackground | ViewBackgroundKwds): Schema-defined ``view`` property.
        viewportHeight (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport height of the view. If the view size exceeds the viewport height, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``height``)
        viewportWidth (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport width of the view. If the view size exceeds the viewport width, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``width``)
        visible (bool | ExprRef | dict[str, Any]): The default visibility of the view. An invisible view is removed from the layout and not rendered. For context, see toggleable view visibility. **Default:** ``true``
        width (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Width of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default:** ``"container"``
        zindex (float): Z-order among sibling views in a composition. Higher values render later. Views with equal values render in declaration order. This does not affect layout order. __Default value:__ ``0``
        *charts: Child plots.

    Returns:
        A renderable ``LayerChart``.

    Raises:
        SchemaValidationError: If the composed specification is invalid when serialized.
    """
    properties = {
        "aspectRatio": aspectRatio,
        "assembly": assembly,
        "axes": axes,
        "background": background,
        "baseUrl": baseUrl,
        "config": config,
        "cursor": cursor,
        "data": data,
        "datasets": datasets,
        "description": description,
        "domainInert": domainInert,
        "encoding": encoding,
        "genome": genome,
        "genomes": genomes,
        "height": height,
        "legends": legends,
        "name": name,
        "opacity": opacity,
        "overhang": overhang,
        "padding": padding,
        "params": params,
        "projection": projection,
        "resolve": resolve,
        "scales": scales,
        "templates": templates,
        "theme": theme,
        "title": title,
        "transform": transform,
        "view": view,
        "viewportHeight": viewportHeight,
        "viewportWidth": viewportWidth,
        "visible": visible,
        "width": width,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.chart import LayerChart

    return LayerChart(layer=cast(Any, list(charts)), **defined)


def hconcat(
    *charts: TopLevelSpec | ImportedView,
    annotate: Sequence[core.UnitSpec | dict[str, Any] | core.LayerSpec]
    | UndefinedType = Undefined,
    assembly: str | UndefinedType = Undefined,
    axes: AxesKwds | UndefinedType = Undefined,
    background: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseUrl: str | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    cursor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    data: Any | UndefinedType = Undefined,
    datasets: dict[str, Any] | UndefinedType = Undefined,
    description: str | Sequence[str] | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    encoding: core.Encoding | EncodingKwds | UndefinedType = Undefined,
    genome: core.UrlGenomeConfig
    | dict[str, Any]
    | core.InlineGenomeConfig
    | core.GenomeConfigBase
    | UndefinedType = Undefined,
    genomes: dict[str, Any] | UndefinedType = Undefined,
    height: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    legends: LegendsKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    overhang: core.OverhangConfig | dict[str, Any] | UndefinedType = Undefined,
    padding: core.Paddings | PaddingsKwds | float | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | UndefinedType = Undefined,
    resolve: ResolveKwds | UndefinedType = Undefined,
    scales: ScalesKwds | UndefinedType = Undefined,
    separator: bool
    | core.SeparatorProps
    | SeparatorPropsKwds
    | UndefinedType = Undefined,
    spacing: float | UndefinedType = Undefined,
    templates: dict[str, Any] | UndefinedType = Undefined,
    theme: BuiltInThemeName_T
    | Sequence[BuiltInThemeName_T]
    | UndefinedType = Undefined,
    title: str | core.Title | TitleKwds | UndefinedType = Undefined,
    transform: Sequence[
        core.IndexDendrogramParams
        | dict[str, Any]
        | core.SiblingOrderedDendrogramParams
        | core.ExplicitlyOrderedDendrogramParams
        | core.AlignmentMismatchesParams
        | core.AggregateParams
        | core.CollectParams
        | core.ValuesParams
        | core.BranchParams
        | core.PublishParams
        | core.CoverageParams
        | core.CategoricalCoverageParams
        | core.CoordinateLookupParams
        | core.CrossParams
        | core.Displace1DParams
        | core.Displace2DParams
        | core.FlattenDelimitedParams
        | core.FormulaParams
        | core.LookupParams
        | core.ExprFilterParams
        | core.SelectionFilterParams
        | core.AxisLabelLayoutParams
        | core.FilterScoredLabelsParams
        | core.FlattenParams
        | core.FlattenCompressedExonsParams
        | core.FlattenCigarParams
        | core.FlattenSequenceParams
        | core.IdentifierParams
        | core.JoinAggregateParams
        | core.LinearizeGenomicCoordinateParams
        | core.MeasureTextParams
        | core.TruncateTextParams
        | core.PackLegendLabelsParams
        | core.MergeFacetsParams
        | core.PileupParams
        | core.ProjectFieldsParams
        | core.ProjectExcludeParams
        | core.RegexExtractParams
        | core.RegexFoldParams
        | core.SampleParams
        | core.SetIntersectionParams
        | core.StackParams
        | core.WindowParams
    ]
    | UndefinedType = Undefined,
    viewportHeight: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    viewportWidth: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    width: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> HConcatChart:
    """Return a hconcat composition of the given charts.

    Args:
        annotate (Sequence[UnitSpec | dict[str, Any] | LayerSpec]): Schema-defined ``annotate`` property.
        assembly (str): Default assembly for locus scales that do not define ``scale.assembly``. Can reference either a key in ``genomes`` or a built-in assembly name.
        axes (AxesKwds): Defines properties for axis resolutions used by this view subtree. When a positional scale is declared at the view level, an axis can be created explicitly by declaring the corresponding channel here. Use this when a composed view shares an axis across child views and the axis settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        background (str | ExprRef | dict[str, Any]): Background color of the canvas. Expressions use the root parameter scope and update the canvas and default export background when dependencies change. An expression resolving to ``null`` makes the canvas transparent; exports use white unless their background is explicitly set to ``null``.
        baseUrl (str): The base URL for relative URL data sources and URL imports. The base URLs are inherited in the view hierarchy unless overridden with this property. By default, the top-level view's base URL equals to the visualization specification's base URL.
        config (GenomeSpyConfig | GenomeSpyConfigKwds): Configures defaults for this view subtree. Properties in child views override properties inherited from ancestors.
        cursor (str | ExprRef | dict[str, Any]): Mouse cursor shown while the pointer is inside the view. The deepest matching cursor wins: mark cursor first, then the pointed view, then ancestor views outward toward the root. __Default value:__ browser default
        data (Any): Specifies a data source. If omitted, the data source is inherited from the parent view.
        datasets (dict[str, Any]): Named datasets available to this view and its descendants. A descendant declaration with the same name shadows this declaration. Declare named data here to establish reliable lexical scope and enable scoped runtime updates.
        description (str | Sequence[str]): A description of the view. Can be used for documentation. The description of the top-level view is shown in the toolbar of the GenomeSpy App.
        domainInert (bool): If true, this view and its descendants do not contribute to scale domains. Child views inherit this flag automatically. **Default value:** ``false``
        encoding (Encoding | EncodingKwds): Specifies how data are encoded using the visual channels.
        genome (UrlGenomeConfig | dict[str, Any] | InlineGenomeConfig | GenomeConfigBase): Schema-defined ``genome`` property.
        genomes (dict[str, Any]): Named genome assembly definitions. Each object key is the assembly name.
        height (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Height of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default value:** ``"container"``
        legends (LegendsKwds): Defines properties for legend resolutions used by this view subtree. Use this when a composed view shares a legend across child views and the legend settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        name (str): An explicit name used to address the view. It is recommended to keep names unique among siblings. In the App (where view state is bookmarkable), the name must be unique within its import scope for views with configurable visibility, etc.
        overhang (OverhangConfig | dict[str, Any]): Controls whether external overhang on each edge reserves layout space. Setting an edge to false lets axes, titles, legends, or custom view overhang overlap nearby content while remaining visible. **Default value:** all edges reserve overhang
        padding (Paddings | PaddingsKwds | float): Padding applied to the view. Accepts either a number representing pixels or an object specifying separate paddings for each edge. Examples: - ``padding: 10`` - ``padding: { top: 10, right: 20, bottom: 10, left: 20 }`` **Default value:** ``0``
        params (Sequence[PlainValueParameter | dict[str, Any] | TransitionedValueParameter | PlainExprParameter | TransitionedExprParameter | DebouncedExprParameter | PositionalIntervalSelectionParameter | GradientIntervalSelectionParameterColor | GradientIntervalSelectionParameterFill | GradientIntervalSelectionParameterStroke | RecordSelectionParameter | CategorySelectionParameterX | CategorySelectionParameterY | CategorySelectionParameterColor | CategorySelectionParameterFill | CategorySelectionParameterStroke | CategorySelectionParameterShape | RulerParameter]): Dynamic variables that parameterize a visualization.
        resolve (ResolveKwds): Specifies how scales, axes, and legends are resolved in the view hierarchy. If legend resolution is not configured explicitly, it follows the corresponding scale resolution.
        scales (ScalesKwds): Defines properties for scale resolutions used by this view subtree. A scale declaration does not create an axis; declare the corresponding ``axes`` property when an axis is needed without a positional encoding. Use this when a composed view shares a scale across child views and the scale settings, such as the visible domain, belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error. Expression references in these scale properties use this view's parameter scope and can access parameters declared here or on ancestors.
        separator (bool | SeparatorProps | SeparatorPropsKwds): Draws separator rules between visible child views. The separators are centered within the spacing gaps and do not affect layout. If ``true``, the defaults are equivalent to: ``{"type":"rule","size":1,"color":"#ccc","opacity":1,"strokeDash":[4,4],"strokeCap":"butt"}`` Use ``includePlotMargin`` to control whether the separators extend into the plot margin. __Default value:__ ``false``
        spacing (float): The gap between the views, in pixels.
        templates (dict[str, Any]): Schema-defined ``templates`` property.
        theme (BuiltInThemeName_T | Sequence[BuiltInThemeName_T]): Selects built-in theme preset(s) for the whole visualization.
        title (str | Title | TitleKwds): View title.
        transform (Sequence[IndexDendrogramParams | dict[str, Any] | SiblingOrderedDendrogramParams | ExplicitlyOrderedDendrogramParams | AlignmentMismatchesParams | AggregateParams | CollectParams | ValuesParams | BranchParams | PublishParams | CoverageParams | CategoricalCoverageParams | CoordinateLookupParams | CrossParams | Displace1DParams | Displace2DParams | FlattenDelimitedParams | FormulaParams | LookupParams | ExprFilterParams | SelectionFilterParams | AxisLabelLayoutParams | FilterScoredLabelsParams | FlattenParams | FlattenCompressedExonsParams | FlattenCigarParams | FlattenSequenceParams | IdentifierParams | JoinAggregateParams | LinearizeGenomicCoordinateParams | MeasureTextParams | TruncateTextParams | PackLegendLabelsParams | MergeFacetsParams | PileupParams | ProjectFieldsParams | ProjectExcludeParams | RegexExtractParams | RegexFoldParams | SampleParams | SetIntersectionParams | StackParams | WindowParams]): An array of transformations applied to the data before visual encoding.
        viewportHeight (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport height of the view. If the view size exceeds the viewport height, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``height``)
        viewportWidth (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport width of the view. If the view size exceeds the viewport width, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``width``)
        visible (bool | ExprRef | dict[str, Any]): The default visibility of the view. An invisible view is removed from the layout and not rendered. For context, see toggleable view visibility. **Default:** ``true``
        width (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Width of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default:** ``"container"``
        zindex (float): Z-order among sibling views in a composition. Higher values render later. Views with equal values render in declaration order. This does not affect layout order. __Default value:__ ``0``
        *charts: Child plots.

    Returns:
        A renderable ``HConcatChart``.

    Raises:
        SchemaValidationError: If the composed specification is invalid when serialized.
    """
    properties = {
        "annotate": annotate,
        "assembly": assembly,
        "axes": axes,
        "background": background,
        "baseUrl": baseUrl,
        "config": config,
        "cursor": cursor,
        "data": data,
        "datasets": datasets,
        "description": description,
        "domainInert": domainInert,
        "encoding": encoding,
        "genome": genome,
        "genomes": genomes,
        "height": height,
        "legends": legends,
        "name": name,
        "overhang": overhang,
        "padding": padding,
        "params": params,
        "resolve": resolve,
        "scales": scales,
        "separator": separator,
        "spacing": spacing,
        "templates": templates,
        "theme": theme,
        "title": title,
        "transform": transform,
        "viewportHeight": viewportHeight,
        "viewportWidth": viewportWidth,
        "visible": visible,
        "width": width,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.chart import HConcatChart

    return HConcatChart(hconcat=cast(Any, list(charts)), **defined)


def vconcat(
    *charts: TopLevelSpec | ImportedView,
    annotate: Sequence[core.UnitSpec | dict[str, Any] | core.LayerSpec]
    | UndefinedType = Undefined,
    assembly: str | UndefinedType = Undefined,
    axes: AxesKwds | UndefinedType = Undefined,
    background: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseUrl: str | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    cursor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    data: Any | UndefinedType = Undefined,
    datasets: dict[str, Any] | UndefinedType = Undefined,
    description: str | Sequence[str] | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    encoding: core.Encoding | EncodingKwds | UndefinedType = Undefined,
    genome: core.UrlGenomeConfig
    | dict[str, Any]
    | core.InlineGenomeConfig
    | core.GenomeConfigBase
    | UndefinedType = Undefined,
    genomes: dict[str, Any] | UndefinedType = Undefined,
    height: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    legends: LegendsKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    overhang: core.OverhangConfig | dict[str, Any] | UndefinedType = Undefined,
    padding: core.Paddings | PaddingsKwds | float | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | UndefinedType = Undefined,
    resolve: ResolveKwds | UndefinedType = Undefined,
    scales: ScalesKwds | UndefinedType = Undefined,
    separator: bool
    | core.SeparatorProps
    | SeparatorPropsKwds
    | UndefinedType = Undefined,
    spacing: float | UndefinedType = Undefined,
    templates: dict[str, Any] | UndefinedType = Undefined,
    theme: BuiltInThemeName_T
    | Sequence[BuiltInThemeName_T]
    | UndefinedType = Undefined,
    title: str | core.Title | TitleKwds | UndefinedType = Undefined,
    transform: Sequence[
        core.IndexDendrogramParams
        | dict[str, Any]
        | core.SiblingOrderedDendrogramParams
        | core.ExplicitlyOrderedDendrogramParams
        | core.AlignmentMismatchesParams
        | core.AggregateParams
        | core.CollectParams
        | core.ValuesParams
        | core.BranchParams
        | core.PublishParams
        | core.CoverageParams
        | core.CategoricalCoverageParams
        | core.CoordinateLookupParams
        | core.CrossParams
        | core.Displace1DParams
        | core.Displace2DParams
        | core.FlattenDelimitedParams
        | core.FormulaParams
        | core.LookupParams
        | core.ExprFilterParams
        | core.SelectionFilterParams
        | core.AxisLabelLayoutParams
        | core.FilterScoredLabelsParams
        | core.FlattenParams
        | core.FlattenCompressedExonsParams
        | core.FlattenCigarParams
        | core.FlattenSequenceParams
        | core.IdentifierParams
        | core.JoinAggregateParams
        | core.LinearizeGenomicCoordinateParams
        | core.MeasureTextParams
        | core.TruncateTextParams
        | core.PackLegendLabelsParams
        | core.MergeFacetsParams
        | core.PileupParams
        | core.ProjectFieldsParams
        | core.ProjectExcludeParams
        | core.RegexExtractParams
        | core.RegexFoldParams
        | core.SampleParams
        | core.SetIntersectionParams
        | core.StackParams
        | core.WindowParams
    ]
    | UndefinedType = Undefined,
    viewportHeight: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    viewportWidth: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    width: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> VConcatChart:
    """Return a vconcat composition of the given charts.

    Args:
        annotate (Sequence[UnitSpec | dict[str, Any] | LayerSpec]): Schema-defined ``annotate`` property.
        assembly (str): Default assembly for locus scales that do not define ``scale.assembly``. Can reference either a key in ``genomes`` or a built-in assembly name.
        axes (AxesKwds): Defines properties for axis resolutions used by this view subtree. When a positional scale is declared at the view level, an axis can be created explicitly by declaring the corresponding channel here. Use this when a composed view shares an axis across child views and the axis settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        background (str | ExprRef | dict[str, Any]): Background color of the canvas. Expressions use the root parameter scope and update the canvas and default export background when dependencies change. An expression resolving to ``null`` makes the canvas transparent; exports use white unless their background is explicitly set to ``null``.
        baseUrl (str): The base URL for relative URL data sources and URL imports. The base URLs are inherited in the view hierarchy unless overridden with this property. By default, the top-level view's base URL equals to the visualization specification's base URL.
        config (GenomeSpyConfig | GenomeSpyConfigKwds): Configures defaults for this view subtree. Properties in child views override properties inherited from ancestors.
        cursor (str | ExprRef | dict[str, Any]): Mouse cursor shown while the pointer is inside the view. The deepest matching cursor wins: mark cursor first, then the pointed view, then ancestor views outward toward the root. __Default value:__ browser default
        data (Any): Specifies a data source. If omitted, the data source is inherited from the parent view.
        datasets (dict[str, Any]): Named datasets available to this view and its descendants. A descendant declaration with the same name shadows this declaration. Declare named data here to establish reliable lexical scope and enable scoped runtime updates.
        description (str | Sequence[str]): A description of the view. Can be used for documentation. The description of the top-level view is shown in the toolbar of the GenomeSpy App.
        domainInert (bool): If true, this view and its descendants do not contribute to scale domains. Child views inherit this flag automatically. **Default value:** ``false``
        encoding (Encoding | EncodingKwds): Specifies how data are encoded using the visual channels.
        genome (UrlGenomeConfig | dict[str, Any] | InlineGenomeConfig | GenomeConfigBase): Schema-defined ``genome`` property.
        genomes (dict[str, Any]): Named genome assembly definitions. Each object key is the assembly name.
        height (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Height of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default value:** ``"container"``
        legends (LegendsKwds): Defines properties for legend resolutions used by this view subtree. Use this when a composed view shares a legend across child views and the legend settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        name (str): An explicit name used to address the view. It is recommended to keep names unique among siblings. In the App (where view state is bookmarkable), the name must be unique within its import scope for views with configurable visibility, etc.
        overhang (OverhangConfig | dict[str, Any]): Controls whether external overhang on each edge reserves layout space. Setting an edge to false lets axes, titles, legends, or custom view overhang overlap nearby content while remaining visible. **Default value:** all edges reserve overhang
        padding (Paddings | PaddingsKwds | float): Padding applied to the view. Accepts either a number representing pixels or an object specifying separate paddings for each edge. Examples: - ``padding: 10`` - ``padding: { top: 10, right: 20, bottom: 10, left: 20 }`` **Default value:** ``0``
        params (Sequence[PlainValueParameter | dict[str, Any] | TransitionedValueParameter | PlainExprParameter | TransitionedExprParameter | DebouncedExprParameter | PositionalIntervalSelectionParameter | GradientIntervalSelectionParameterColor | GradientIntervalSelectionParameterFill | GradientIntervalSelectionParameterStroke | RecordSelectionParameter | CategorySelectionParameterX | CategorySelectionParameterY | CategorySelectionParameterColor | CategorySelectionParameterFill | CategorySelectionParameterStroke | CategorySelectionParameterShape | RulerParameter]): Dynamic variables that parameterize a visualization.
        resolve (ResolveKwds): Specifies how scales, axes, and legends are resolved in the view hierarchy. If legend resolution is not configured explicitly, it follows the corresponding scale resolution.
        scales (ScalesKwds): Defines properties for scale resolutions used by this view subtree. A scale declaration does not create an axis; declare the corresponding ``axes`` property when an axis is needed without a positional encoding. Use this when a composed view shares a scale across child views and the scale settings, such as the visible domain, belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error. Expression references in these scale properties use this view's parameter scope and can access parameters declared here or on ancestors.
        separator (bool | SeparatorProps | SeparatorPropsKwds): Draws separator rules between visible child views. The separators are centered within the spacing gaps and do not affect layout. If ``true``, the defaults are equivalent to: ``{"type":"rule","size":1,"color":"#ccc","opacity":1,"strokeDash":[4,4],"strokeCap":"butt"}`` Use ``includePlotMargin`` to control whether the separators extend into the plot margin. __Default value:__ ``false``
        spacing (float): The gap between the views, in pixels.
        templates (dict[str, Any]): Schema-defined ``templates`` property.
        theme (BuiltInThemeName_T | Sequence[BuiltInThemeName_T]): Selects built-in theme preset(s) for the whole visualization.
        title (str | Title | TitleKwds): View title.
        transform (Sequence[IndexDendrogramParams | dict[str, Any] | SiblingOrderedDendrogramParams | ExplicitlyOrderedDendrogramParams | AlignmentMismatchesParams | AggregateParams | CollectParams | ValuesParams | BranchParams | PublishParams | CoverageParams | CategoricalCoverageParams | CoordinateLookupParams | CrossParams | Displace1DParams | Displace2DParams | FlattenDelimitedParams | FormulaParams | LookupParams | ExprFilterParams | SelectionFilterParams | AxisLabelLayoutParams | FilterScoredLabelsParams | FlattenParams | FlattenCompressedExonsParams | FlattenCigarParams | FlattenSequenceParams | IdentifierParams | JoinAggregateParams | LinearizeGenomicCoordinateParams | MeasureTextParams | TruncateTextParams | PackLegendLabelsParams | MergeFacetsParams | PileupParams | ProjectFieldsParams | ProjectExcludeParams | RegexExtractParams | RegexFoldParams | SampleParams | SetIntersectionParams | StackParams | WindowParams]): An array of transformations applied to the data before visual encoding.
        viewportHeight (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport height of the view. If the view size exceeds the viewport height, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``height``)
        viewportWidth (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport width of the view. If the view size exceeds the viewport width, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``width``)
        visible (bool | ExprRef | dict[str, Any]): The default visibility of the view. An invisible view is removed from the layout and not rendered. For context, see toggleable view visibility. **Default:** ``true``
        width (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Width of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default:** ``"container"``
        zindex (float): Z-order among sibling views in a composition. Higher values render later. Views with equal values render in declaration order. This does not affect layout order. __Default value:__ ``0``
        *charts: Child plots.

    Returns:
        A renderable ``VConcatChart``.

    Raises:
        SchemaValidationError: If the composed specification is invalid when serialized.
    """
    properties = {
        "annotate": annotate,
        "assembly": assembly,
        "axes": axes,
        "background": background,
        "baseUrl": baseUrl,
        "config": config,
        "cursor": cursor,
        "data": data,
        "datasets": datasets,
        "description": description,
        "domainInert": domainInert,
        "encoding": encoding,
        "genome": genome,
        "genomes": genomes,
        "height": height,
        "legends": legends,
        "name": name,
        "overhang": overhang,
        "padding": padding,
        "params": params,
        "resolve": resolve,
        "scales": scales,
        "separator": separator,
        "spacing": spacing,
        "templates": templates,
        "theme": theme,
        "title": title,
        "transform": transform,
        "viewportHeight": viewportHeight,
        "viewportWidth": viewportWidth,
        "visible": visible,
        "width": width,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.chart import VConcatChart

    return VConcatChart(vconcat=cast(Any, list(charts)), **defined)


def concat(
    *charts: TopLevelSpec | ImportedView,
    columns: float,
    assembly: str | UndefinedType = Undefined,
    axes: AxesKwds | UndefinedType = Undefined,
    background: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseUrl: str | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    cursor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    data: Any | UndefinedType = Undefined,
    datasets: dict[str, Any] | UndefinedType = Undefined,
    description: str | Sequence[str] | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    encoding: core.Encoding | EncodingKwds | UndefinedType = Undefined,
    genome: core.UrlGenomeConfig
    | dict[str, Any]
    | core.InlineGenomeConfig
    | core.GenomeConfigBase
    | UndefinedType = Undefined,
    genomes: dict[str, Any] | UndefinedType = Undefined,
    height: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    legends: LegendsKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    overhang: core.OverhangConfig | dict[str, Any] | UndefinedType = Undefined,
    padding: core.Paddings | PaddingsKwds | float | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | UndefinedType = Undefined,
    resolve: ResolveKwds | UndefinedType = Undefined,
    scales: ScalesKwds | UndefinedType = Undefined,
    separator: bool
    | core.SeparatorProps
    | SeparatorPropsKwds
    | UndefinedType = Undefined,
    spacing: float | UndefinedType = Undefined,
    templates: dict[str, Any] | UndefinedType = Undefined,
    theme: BuiltInThemeName_T
    | Sequence[BuiltInThemeName_T]
    | UndefinedType = Undefined,
    title: str | core.Title | TitleKwds | UndefinedType = Undefined,
    transform: Sequence[
        core.IndexDendrogramParams
        | dict[str, Any]
        | core.SiblingOrderedDendrogramParams
        | core.ExplicitlyOrderedDendrogramParams
        | core.AlignmentMismatchesParams
        | core.AggregateParams
        | core.CollectParams
        | core.ValuesParams
        | core.BranchParams
        | core.PublishParams
        | core.CoverageParams
        | core.CategoricalCoverageParams
        | core.CoordinateLookupParams
        | core.CrossParams
        | core.Displace1DParams
        | core.Displace2DParams
        | core.FlattenDelimitedParams
        | core.FormulaParams
        | core.LookupParams
        | core.ExprFilterParams
        | core.SelectionFilterParams
        | core.AxisLabelLayoutParams
        | core.FilterScoredLabelsParams
        | core.FlattenParams
        | core.FlattenCompressedExonsParams
        | core.FlattenCigarParams
        | core.FlattenSequenceParams
        | core.IdentifierParams
        | core.JoinAggregateParams
        | core.LinearizeGenomicCoordinateParams
        | core.MeasureTextParams
        | core.TruncateTextParams
        | core.PackLegendLabelsParams
        | core.MergeFacetsParams
        | core.PileupParams
        | core.ProjectFieldsParams
        | core.ProjectExcludeParams
        | core.RegexExtractParams
        | core.RegexFoldParams
        | core.SampleParams
        | core.SetIntersectionParams
        | core.StackParams
        | core.WindowParams
    ]
    | UndefinedType = Undefined,
    viewportHeight: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    viewportWidth: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    width: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> ConcatChart:
    """Return a concat composition of the given charts.

    Args:
        columns (float): The number of columns in the grid.
        assembly (str): Default assembly for locus scales that do not define ``scale.assembly``. Can reference either a key in ``genomes`` or a built-in assembly name.
        axes (AxesKwds): Defines properties for axis resolutions used by this view subtree. When a positional scale is declared at the view level, an axis can be created explicitly by declaring the corresponding channel here. Use this when a composed view shares an axis across child views and the axis settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        background (str | ExprRef | dict[str, Any]): Background color of the canvas. Expressions use the root parameter scope and update the canvas and default export background when dependencies change. An expression resolving to ``null`` makes the canvas transparent; exports use white unless their background is explicitly set to ``null``.
        baseUrl (str): The base URL for relative URL data sources and URL imports. The base URLs are inherited in the view hierarchy unless overridden with this property. By default, the top-level view's base URL equals to the visualization specification's base URL.
        config (GenomeSpyConfig | GenomeSpyConfigKwds): Configures defaults for this view subtree. Properties in child views override properties inherited from ancestors.
        cursor (str | ExprRef | dict[str, Any]): Mouse cursor shown while the pointer is inside the view. The deepest matching cursor wins: mark cursor first, then the pointed view, then ancestor views outward toward the root. __Default value:__ browser default
        data (Any): Specifies a data source. If omitted, the data source is inherited from the parent view.
        datasets (dict[str, Any]): Named datasets available to this view and its descendants. A descendant declaration with the same name shadows this declaration. Declare named data here to establish reliable lexical scope and enable scoped runtime updates.
        description (str | Sequence[str]): A description of the view. Can be used for documentation. The description of the top-level view is shown in the toolbar of the GenomeSpy App.
        domainInert (bool): If true, this view and its descendants do not contribute to scale domains. Child views inherit this flag automatically. **Default value:** ``false``
        encoding (Encoding | EncodingKwds): Specifies how data are encoded using the visual channels.
        genome (UrlGenomeConfig | dict[str, Any] | InlineGenomeConfig | GenomeConfigBase): Schema-defined ``genome`` property.
        genomes (dict[str, Any]): Named genome assembly definitions. Each object key is the assembly name.
        height (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Height of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default value:** ``"container"``
        legends (LegendsKwds): Defines properties for legend resolutions used by this view subtree. Use this when a composed view shares a legend across child views and the legend settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        name (str): An explicit name used to address the view. It is recommended to keep names unique among siblings. In the App (where view state is bookmarkable), the name must be unique within its import scope for views with configurable visibility, etc.
        overhang (OverhangConfig | dict[str, Any]): Controls whether external overhang on each edge reserves layout space. Setting an edge to false lets axes, titles, legends, or custom view overhang overlap nearby content while remaining visible. **Default value:** all edges reserve overhang
        padding (Paddings | PaddingsKwds | float): Padding applied to the view. Accepts either a number representing pixels or an object specifying separate paddings for each edge. Examples: - ``padding: 10`` - ``padding: { top: 10, right: 20, bottom: 10, left: 20 }`` **Default value:** ``0``
        params (Sequence[PlainValueParameter | dict[str, Any] | TransitionedValueParameter | PlainExprParameter | TransitionedExprParameter | DebouncedExprParameter | PositionalIntervalSelectionParameter | GradientIntervalSelectionParameterColor | GradientIntervalSelectionParameterFill | GradientIntervalSelectionParameterStroke | RecordSelectionParameter | CategorySelectionParameterX | CategorySelectionParameterY | CategorySelectionParameterColor | CategorySelectionParameterFill | CategorySelectionParameterStroke | CategorySelectionParameterShape | RulerParameter]): Dynamic variables that parameterize a visualization.
        resolve (ResolveKwds): Specifies how scales, axes, and legends are resolved in the view hierarchy. If legend resolution is not configured explicitly, it follows the corresponding scale resolution.
        scales (ScalesKwds): Defines properties for scale resolutions used by this view subtree. A scale declaration does not create an axis; declare the corresponding ``axes`` property when an axis is needed without a positional encoding. Use this when a composed view shares a scale across child views and the scale settings, such as the visible domain, belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error. Expression references in these scale properties use this view's parameter scope and can access parameters declared here or on ancestors.
        separator (bool | SeparatorProps | SeparatorPropsKwds): Draws separator rules between visible child views. The separators are centered within the spacing gaps and do not affect layout. If ``true``, the defaults are equivalent to: ``{"type":"rule","size":1,"color":"#ccc","opacity":1,"strokeDash":[4,4],"strokeCap":"butt"}`` Use ``includePlotMargin`` to control whether the separators extend into the plot margin. __Default value:__ ``false``
        spacing (float): The gap between the views, in pixels.
        templates (dict[str, Any]): Schema-defined ``templates`` property.
        theme (BuiltInThemeName_T | Sequence[BuiltInThemeName_T]): Selects built-in theme preset(s) for the whole visualization.
        title (str | Title | TitleKwds): View title.
        transform (Sequence[IndexDendrogramParams | dict[str, Any] | SiblingOrderedDendrogramParams | ExplicitlyOrderedDendrogramParams | AlignmentMismatchesParams | AggregateParams | CollectParams | ValuesParams | BranchParams | PublishParams | CoverageParams | CategoricalCoverageParams | CoordinateLookupParams | CrossParams | Displace1DParams | Displace2DParams | FlattenDelimitedParams | FormulaParams | LookupParams | ExprFilterParams | SelectionFilterParams | AxisLabelLayoutParams | FilterScoredLabelsParams | FlattenParams | FlattenCompressedExonsParams | FlattenCigarParams | FlattenSequenceParams | IdentifierParams | JoinAggregateParams | LinearizeGenomicCoordinateParams | MeasureTextParams | TruncateTextParams | PackLegendLabelsParams | MergeFacetsParams | PileupParams | ProjectFieldsParams | ProjectExcludeParams | RegexExtractParams | RegexFoldParams | SampleParams | SetIntersectionParams | StackParams | WindowParams]): An array of transformations applied to the data before visual encoding.
        viewportHeight (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport height of the view. If the view size exceeds the viewport height, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``height``)
        viewportWidth (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport width of the view. If the view size exceeds the viewport width, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``width``)
        visible (bool | ExprRef | dict[str, Any]): The default visibility of the view. An invisible view is removed from the layout and not rendered. For context, see toggleable view visibility. **Default:** ``true``
        width (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Width of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default:** ``"container"``
        zindex (float): Z-order among sibling views in a composition. Higher values render later. Views with equal values render in declaration order. This does not affect layout order. __Default value:__ ``0``
        *charts: Child plots.

    Returns:
        A renderable ``ConcatChart``.

    Raises:
        SchemaValidationError: If the composed specification is invalid when serialized.
    """
    properties = {
        "columns": columns,
        "assembly": assembly,
        "axes": axes,
        "background": background,
        "baseUrl": baseUrl,
        "config": config,
        "cursor": cursor,
        "data": data,
        "datasets": datasets,
        "description": description,
        "domainInert": domainInert,
        "encoding": encoding,
        "genome": genome,
        "genomes": genomes,
        "height": height,
        "legends": legends,
        "name": name,
        "overhang": overhang,
        "padding": padding,
        "params": params,
        "resolve": resolve,
        "scales": scales,
        "separator": separator,
        "spacing": spacing,
        "templates": templates,
        "theme": theme,
        "title": title,
        "transform": transform,
        "viewportHeight": viewportHeight,
        "viewportWidth": viewportWidth,
        "visible": visible,
        "width": width,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.chart import ConcatChart

    return ConcatChart(concat=cast(Any, list(charts)), **defined)


def multiscale(
    *charts: TopLevelSpec | ImportedView,
    stops: Sequence[float | core.ExprRef | dict[str, Any]]
    | core.FadedMultiscaleStops
    | dict[str, Any]
    | core.TransitionedMultiscaleStops,
    aspectRatio: float | UndefinedType = Undefined,
    assembly: str | UndefinedType = Undefined,
    axes: AxesKwds | UndefinedType = Undefined,
    background: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseUrl: str | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    cursor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    data: Any | UndefinedType = Undefined,
    datasets: dict[str, Any] | UndefinedType = Undefined,
    description: str | Sequence[str] | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    encoding: core.Encoding | EncodingKwds | UndefinedType = Undefined,
    genome: core.UrlGenomeConfig
    | dict[str, Any]
    | core.InlineGenomeConfig
    | core.GenomeConfigBase
    | UndefinedType = Undefined,
    genomes: dict[str, Any] | UndefinedType = Undefined,
    height: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    legends: LegendsKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    opacity: float
    | core.DynamicOpacity
    | DynamicOpacityKwds
    | core.ExprRef
    | dict[str, Any]
    | UndefinedType = Undefined,
    overhang: core.OverhangConfig | dict[str, Any] | UndefinedType = Undefined,
    padding: core.Paddings | PaddingsKwds | float | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | UndefinedType = Undefined,
    resolve: ResolveKwds | UndefinedType = Undefined,
    scales: ScalesKwds | UndefinedType = Undefined,
    templates: dict[str, Any] | UndefinedType = Undefined,
    theme: BuiltInThemeName_T
    | Sequence[BuiltInThemeName_T]
    | UndefinedType = Undefined,
    title: str | core.Title | TitleKwds | UndefinedType = Undefined,
    transform: Sequence[
        core.IndexDendrogramParams
        | dict[str, Any]
        | core.SiblingOrderedDendrogramParams
        | core.ExplicitlyOrderedDendrogramParams
        | core.AlignmentMismatchesParams
        | core.AggregateParams
        | core.CollectParams
        | core.ValuesParams
        | core.BranchParams
        | core.PublishParams
        | core.CoverageParams
        | core.CategoricalCoverageParams
        | core.CoordinateLookupParams
        | core.CrossParams
        | core.Displace1DParams
        | core.Displace2DParams
        | core.FlattenDelimitedParams
        | core.FormulaParams
        | core.LookupParams
        | core.ExprFilterParams
        | core.SelectionFilterParams
        | core.AxisLabelLayoutParams
        | core.FilterScoredLabelsParams
        | core.FlattenParams
        | core.FlattenCompressedExonsParams
        | core.FlattenCigarParams
        | core.FlattenSequenceParams
        | core.IdentifierParams
        | core.JoinAggregateParams
        | core.LinearizeGenomicCoordinateParams
        | core.MeasureTextParams
        | core.TruncateTextParams
        | core.PackLegendLabelsParams
        | core.MergeFacetsParams
        | core.PileupParams
        | core.ProjectFieldsParams
        | core.ProjectExcludeParams
        | core.RegexExtractParams
        | core.RegexFoldParams
        | core.SampleParams
        | core.SetIntersectionParams
        | core.StackParams
        | core.WindowParams
    ]
    | UndefinedType = Undefined,
    view: core.ViewBackground | ViewBackgroundKwds | UndefinedType = Undefined,
    viewportHeight: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    viewportWidth: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    width: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> MultiscaleChart:
    """Return a multiscale composition of the given charts.

    Args:
        stops (Sequence[float | ExprRef | dict[str, Any]] | FadedMultiscaleStops | dict[str, Any] | TransitionedMultiscaleStops): Stop definition that controls transitions between the multiscale levels. - ``number[]`` is shorthand for ``{ metric: "unitsPerPixel", values: ... }`` - ``(number | ExprRef)[]`` supports mixed constants and expressions - Object form allows configuring metric, channel, and fade.
        aspectRatio (float): Width divided by height of the plotting area. Set ``width`` and omit ``height`` to derive the height from the allocated width. A ratio of ``1`` produces a square. Guides and padding occupy their own space. Supported on standalone plots and plots nested only in concatenations. Use ``viewportHeight`` on the plot or a nested concat to scroll vertically. Omit ``viewportWidth`` on the plot and all enclosing concats. On an overlaid plot, set the ratio on the outer view.
        assembly (str): Default assembly for locus scales that do not define ``scale.assembly``. Can reference either a key in ``genomes`` or a built-in assembly name.
        axes (AxesKwds): Defines properties for axis resolutions used by this view subtree. When a positional scale is declared at the view level, an axis can be created explicitly by declaring the corresponding channel here. Use this when a composed view shares an axis across child views and the axis settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        background (str | ExprRef | dict[str, Any]): Background color of the canvas. Expressions use the root parameter scope and update the canvas and default export background when dependencies change. An expression resolving to ``null`` makes the canvas transparent; exports use white unless their background is explicitly set to ``null``.
        baseUrl (str): The base URL for relative URL data sources and URL imports. The base URLs are inherited in the view hierarchy unless overridden with this property. By default, the top-level view's base URL equals to the visualization specification's base URL.
        config (GenomeSpyConfig | GenomeSpyConfigKwds): Configures defaults for this view subtree. Properties in child views override properties inherited from ancestors.
        cursor (str | ExprRef | dict[str, Any]): Mouse cursor shown while the pointer is inside the view. The deepest matching cursor wins: mark cursor first, then the pointed view, then ancestor views outward toward the root. __Default value:__ browser default
        data (Any): Specifies a data source. If omitted, the data source is inherited from the parent view.
        datasets (dict[str, Any]): Named datasets available to this view and its descendants. A descendant declaration with the same name shadows this declaration. Declare named data here to establish reliable lexical scope and enable scoped runtime updates.
        description (str | Sequence[str]): A description of the view. Can be used for documentation. The description of the top-level view is shown in the toolbar of the GenomeSpy App.
        domainInert (bool): If true, this view and its descendants do not contribute to scale domains. Child views inherit this flag automatically. **Default value:** ``false``
        encoding (Encoding | EncodingKwds): Specifies how data are encoded using the visual channels.
        genome (UrlGenomeConfig | dict[str, Any] | InlineGenomeConfig | GenomeConfigBase): Schema-defined ``genome`` property.
        genomes (dict[str, Any]): Named genome assembly definitions. Each object key is the assembly name.
        height (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Height of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default value:** ``"container"``
        legends (LegendsKwds): Defines properties for legend resolutions used by this view subtree. Use this when a composed view shares a legend across child views and the legend settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        name (str): An explicit name used to address the view. It is recommended to keep names unique among siblings. In the App (where view state is bookmarkable), the name must be unique within its import scope for views with configurable visibility, etc.
        opacity (float | DynamicOpacity | DynamicOpacityKwds | ExprRef | dict[str, Any]): Opacity of the view and all its children. This can be: - a fixed number between ``0`` and ``1`` - an expression reference (``ExprRef``) - a ``DynamicOpacity`` definition for zoom-dependent opacity Dynamic opacity is useful for semantic zooming where layers are faded in and out as the user zooms. Example: ```json "opacity": { "unitsPerPixel": [100000, 40000], "values": [0, 1] } ``` In this example, the view fades in while zooming in from 100 000 to 40 000 units per pixel. __Default value:__ ``1.0``
        overhang (OverhangConfig | dict[str, Any]): Controls whether external overhang on each edge reserves layout space. Setting an edge to false lets axes, titles, legends, or custom view overhang overlap nearby content while remaining visible. **Default value:** all edges reserve overhang
        padding (Paddings | PaddingsKwds | float): Padding applied to the view. Accepts either a number representing pixels or an object specifying separate paddings for each edge. Examples: - ``padding: 10`` - ``padding: { top: 10, right: 20, bottom: 10, left: 20 }`` **Default value:** ``0``
        params (Sequence[PlainValueParameter | dict[str, Any] | TransitionedValueParameter | PlainExprParameter | TransitionedExprParameter | DebouncedExprParameter | PositionalIntervalSelectionParameter | GradientIntervalSelectionParameterColor | GradientIntervalSelectionParameterFill | GradientIntervalSelectionParameterStroke | RecordSelectionParameter | CategorySelectionParameterX | CategorySelectionParameterY | CategorySelectionParameterColor | CategorySelectionParameterFill | CategorySelectionParameterStroke | CategorySelectionParameterShape | RulerParameter]): Dynamic variables that parameterize a visualization.
        resolve (ResolveKwds): Specifies how scales, axes, and legends are resolved in the view hierarchy. If legend resolution is not configured explicitly, it follows the corresponding scale resolution.
        scales (ScalesKwds): Defines properties for scale resolutions used by this view subtree. A scale declaration does not create an axis; declare the corresponding ``axes`` property when an axis is needed without a positional encoding. Use this when a composed view shares a scale across child views and the scale settings, such as the visible domain, belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error. Expression references in these scale properties use this view's parameter scope and can access parameters declared here or on ancestors.
        templates (dict[str, Any]): Schema-defined ``templates`` property.
        theme (BuiltInThemeName_T | Sequence[BuiltInThemeName_T]): Selects built-in theme preset(s) for the whole visualization.
        title (str | Title | TitleKwds): View title.
        transform (Sequence[IndexDendrogramParams | dict[str, Any] | SiblingOrderedDendrogramParams | ExplicitlyOrderedDendrogramParams | AlignmentMismatchesParams | AggregateParams | CollectParams | ValuesParams | BranchParams | PublishParams | CoverageParams | CategoricalCoverageParams | CoordinateLookupParams | CrossParams | Displace1DParams | Displace2DParams | FlattenDelimitedParams | FormulaParams | LookupParams | ExprFilterParams | SelectionFilterParams | AxisLabelLayoutParams | FilterScoredLabelsParams | FlattenParams | FlattenCompressedExonsParams | FlattenCigarParams | FlattenSequenceParams | IdentifierParams | JoinAggregateParams | LinearizeGenomicCoordinateParams | MeasureTextParams | TruncateTextParams | PackLegendLabelsParams | MergeFacetsParams | PileupParams | ProjectFieldsParams | ProjectExcludeParams | RegexExtractParams | RegexFoldParams | SampleParams | SetIntersectionParams | StackParams | WindowParams]): An array of transformations applied to the data before visual encoding.
        view (ViewBackground | ViewBackgroundKwds): Schema-defined ``view`` property.
        viewportHeight (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport height of the view. If the view size exceeds the viewport height, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``height``)
        viewportWidth (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport width of the view. If the view size exceeds the viewport width, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``width``)
        visible (bool | ExprRef | dict[str, Any]): The default visibility of the view. An invisible view is removed from the layout and not rendered. For context, see toggleable view visibility. **Default:** ``true``
        width (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Width of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default:** ``"container"``
        zindex (float): Z-order among sibling views in a composition. Higher values render later. Views with equal values render in declaration order. This does not affect layout order. __Default value:__ ``0``
        *charts: Child plots.

    Returns:
        A renderable ``MultiscaleChart``.

    Raises:
        SchemaValidationError: If the composed specification is invalid when serialized.
    """
    properties = {
        "stops": stops,
        "aspectRatio": aspectRatio,
        "assembly": assembly,
        "axes": axes,
        "background": background,
        "baseUrl": baseUrl,
        "config": config,
        "cursor": cursor,
        "data": data,
        "datasets": datasets,
        "description": description,
        "domainInert": domainInert,
        "encoding": encoding,
        "genome": genome,
        "genomes": genomes,
        "height": height,
        "legends": legends,
        "name": name,
        "opacity": opacity,
        "overhang": overhang,
        "padding": padding,
        "params": params,
        "resolve": resolve,
        "scales": scales,
        "templates": templates,
        "theme": theme,
        "title": title,
        "transform": transform,
        "view": view,
        "viewportHeight": viewportHeight,
        "viewportWidth": viewportWidth,
        "visible": visible,
        "width": width,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.chart import MultiscaleChart

    return MultiscaleChart(multiscale=cast(Any, list(charts)), **defined)


def facet(
    spec: TopLevelSpec | ImportedView,
    *,
    facet: core.FacetMapping | dict[str, Any] | core.FacetFieldDef,
    assembly: str | UndefinedType = Undefined,
    axes: AxesKwds | UndefinedType = Undefined,
    background: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseUrl: str | UndefinedType = Undefined,
    columns: float | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    cursor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    data: Any | UndefinedType = Undefined,
    datasets: dict[str, Any] | UndefinedType = Undefined,
    description: str | Sequence[str] | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    encoding: core.Encoding | EncodingKwds | UndefinedType = Undefined,
    genome: core.UrlGenomeConfig
    | dict[str, Any]
    | core.InlineGenomeConfig
    | core.GenomeConfigBase
    | UndefinedType = Undefined,
    genomes: dict[str, Any] | UndefinedType = Undefined,
    height: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    legends: LegendsKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    overhang: core.OverhangConfig | dict[str, Any] | UndefinedType = Undefined,
    padding: core.Paddings | PaddingsKwds | float | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | UndefinedType = Undefined,
    resolve: ResolveKwds | UndefinedType = Undefined,
    scales: ScalesKwds | UndefinedType = Undefined,
    spacing: float | core.FacetSpacing | dict[str, Any] | UndefinedType = Undefined,
    templates: dict[str, Any] | UndefinedType = Undefined,
    theme: BuiltInThemeName_T
    | Sequence[BuiltInThemeName_T]
    | UndefinedType = Undefined,
    title: str | core.Title | TitleKwds | UndefinedType = Undefined,
    transform: Sequence[
        core.IndexDendrogramParams
        | dict[str, Any]
        | core.SiblingOrderedDendrogramParams
        | core.ExplicitlyOrderedDendrogramParams
        | core.AlignmentMismatchesParams
        | core.AggregateParams
        | core.CollectParams
        | core.ValuesParams
        | core.BranchParams
        | core.PublishParams
        | core.CoverageParams
        | core.CategoricalCoverageParams
        | core.CoordinateLookupParams
        | core.CrossParams
        | core.Displace1DParams
        | core.Displace2DParams
        | core.FlattenDelimitedParams
        | core.FormulaParams
        | core.LookupParams
        | core.ExprFilterParams
        | core.SelectionFilterParams
        | core.AxisLabelLayoutParams
        | core.FilterScoredLabelsParams
        | core.FlattenParams
        | core.FlattenCompressedExonsParams
        | core.FlattenCigarParams
        | core.FlattenSequenceParams
        | core.IdentifierParams
        | core.JoinAggregateParams
        | core.LinearizeGenomicCoordinateParams
        | core.MeasureTextParams
        | core.TruncateTextParams
        | core.PackLegendLabelsParams
        | core.MergeFacetsParams
        | core.PileupParams
        | core.ProjectFieldsParams
        | core.ProjectExcludeParams
        | core.RegexExtractParams
        | core.RegexFoldParams
        | core.SampleParams
        | core.SetIntersectionParams
        | core.StackParams
        | core.WindowParams
    ]
    | UndefinedType = Undefined,
    viewportHeight: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    viewportWidth: core.ViewportSizeDef
    | dict[str, Any]
    | float
    | Literal["container"]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    width: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> FacetChart:
    """Return a facet composition of the given charts.

    Args:
        facet (FacetMapping | dict[str, Any] | FacetFieldDef): Defines the field or fields used to split data into repeated facet cells. A single field definition creates a wrappable series of cells. Use ``row`` and ``column`` to fix the direction or create a two-dimensional facet matrix.
        assembly (str): Default assembly for locus scales that do not define ``scale.assembly``. Can reference either a key in ``genomes`` or a built-in assembly name.
        axes (AxesKwds): Defines properties for axis resolutions used by this view subtree. When a positional scale is declared at the view level, an axis can be created explicitly by declaring the corresponding channel here. Use this when a composed view shares an axis across child views and the axis settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        background (str | ExprRef | dict[str, Any]): Background color of the canvas. Expressions use the root parameter scope and update the canvas and default export background when dependencies change. An expression resolving to ``null`` makes the canvas transparent; exports use white unless their background is explicitly set to ``null``.
        baseUrl (str): The base URL for relative URL data sources and URL imports. The base URLs are inherited in the view hierarchy unless overridden with this property. By default, the top-level view's base URL equals to the visualization specification's base URL.
        columns (float): Wraps a single-field facet into the specified number of columns. Valid only with a direct field definition such as ``facet: { field: "group" }``. Row/column facet mappings do not support wrapping. The count must be a positive integer.
        config (GenomeSpyConfig | GenomeSpyConfigKwds): Configures defaults for this view subtree. Properties in child views override properties inherited from ancestors.
        cursor (str | ExprRef | dict[str, Any]): Mouse cursor shown while the pointer is inside the view. The deepest matching cursor wins: mark cursor first, then the pointed view, then ancestor views outward toward the root. __Default value:__ browser default
        data (Any): Specifies a data source. If omitted, the data source is inherited from the parent view.
        datasets (dict[str, Any]): Named datasets available to this view and its descendants. A descendant declaration with the same name shadows this declaration. Declare named data here to establish reliable lexical scope and enable scoped runtime updates.
        description (str | Sequence[str]): A description of the view. Can be used for documentation. The description of the top-level view is shown in the toolbar of the GenomeSpy App.
        domainInert (bool): If true, this view and its descendants do not contribute to scale domains. Child views inherit this flag automatically. **Default value:** ``false``
        encoding (Encoding | EncodingKwds): Specifies how data are encoded using the visual channels.
        genome (UrlGenomeConfig | dict[str, Any] | InlineGenomeConfig | GenomeConfigBase): Schema-defined ``genome`` property.
        genomes (dict[str, Any]): Named genome assembly definitions. Each object key is the assembly name.
        height (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Height of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default value:** ``"container"``
        legends (LegendsKwds): Defines properties for legend resolutions used by this view subtree. Use this when a composed view shares a legend across child views and the legend settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        name (str): An explicit name used to address the view. It is recommended to keep names unique among siblings. In the App (where view state is bookmarkable), the name must be unique within its import scope for views with configurable visibility, etc.
        overhang (OverhangConfig | dict[str, Any]): Controls whether external overhang on each edge reserves layout space. Setting an edge to false lets axes, titles, legends, or custom view overhang overlap nearby content while remaining visible. **Default value:** all edges reserve overhang
        padding (Paddings | PaddingsKwds | float): Padding applied to the view. Accepts either a number representing pixels or an object specifying separate paddings for each edge. Examples: - ``padding: 10`` - ``padding: { top: 10, right: 20, bottom: 10, left: 20 }`` **Default value:** ``0``
        params (Sequence[PlainValueParameter | dict[str, Any] | TransitionedValueParameter | PlainExprParameter | TransitionedExprParameter | DebouncedExprParameter | PositionalIntervalSelectionParameter | GradientIntervalSelectionParameterColor | GradientIntervalSelectionParameterFill | GradientIntervalSelectionParameterStroke | RecordSelectionParameter | CategorySelectionParameterX | CategorySelectionParameterY | CategorySelectionParameterColor | CategorySelectionParameterFill | CategorySelectionParameterStroke | CategorySelectionParameterShape | RulerParameter]): Dynamic variables that parameterize a visualization.
        resolve (ResolveKwds): Specifies how scales, axes, and legends are resolved in the view hierarchy. If legend resolution is not configured explicitly, it follows the corresponding scale resolution.
        scales (ScalesKwds): Defines properties for scale resolutions used by this view subtree. A scale declaration does not create an axis; declare the corresponding ``axes`` property when an axis is needed without a positional encoding. Use this when a composed view shares a scale across child views and the scale settings, such as the visible domain, belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error. Expression references in these scale properties use this view's parameter scope and can access parameters declared here or on ancestors.
        spacing (float | FacetSpacing | dict[str, Any]): Space in pixels between facet rows and columns, including header bands. A number sets both directions. An object sets each direction separately; omitted directions use the default. Zero removes the gap. __Default value:__ ``10``
        templates (dict[str, Any]): Schema-defined ``templates`` property.
        theme (BuiltInThemeName_T | Sequence[BuiltInThemeName_T]): Selects built-in theme preset(s) for the whole visualization.
        title (str | Title | TitleKwds): View title.
        transform (Sequence[IndexDendrogramParams | dict[str, Any] | SiblingOrderedDendrogramParams | ExplicitlyOrderedDendrogramParams | AlignmentMismatchesParams | AggregateParams | CollectParams | ValuesParams | BranchParams | PublishParams | CoverageParams | CategoricalCoverageParams | CoordinateLookupParams | CrossParams | Displace1DParams | Displace2DParams | FlattenDelimitedParams | FormulaParams | LookupParams | ExprFilterParams | SelectionFilterParams | AxisLabelLayoutParams | FilterScoredLabelsParams | FlattenParams | FlattenCompressedExonsParams | FlattenCigarParams | FlattenSequenceParams | IdentifierParams | JoinAggregateParams | LinearizeGenomicCoordinateParams | MeasureTextParams | TruncateTextParams | PackLegendLabelsParams | MergeFacetsParams | PileupParams | ProjectFieldsParams | ProjectExcludeParams | RegexExtractParams | RegexFoldParams | SampleParams | SetIntersectionParams | StackParams | WindowParams]): An array of transformations applied to the data before visual encoding.
        viewportHeight (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport height of the view. If the view size exceeds the viewport height, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``height``)
        viewportWidth (ViewportSizeDef | dict[str, Any] | float | Literal['container']): Optional viewport width of the view. If the view size exceeds the viewport width, it will be shown with scrollbars. This property implicitly enables clipping. If an expression reference is provided, it must resolve to a number or ``"container"``. **Default:** ``null`` (same as ``width``)
        visible (bool | ExprRef | dict[str, Any]): The default visibility of the view. An invisible view is removed from the layout and not rendered. For context, see toggleable view visibility. **Default:** ``true``
        width (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Width of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default:** ``"container"``
        zindex (float): Z-order among sibling views in a composition. Higher values render later. Views with equal values render in declaration order. This does not affect layout order. __Default value:__ ``0``
        spec: Central or repeated plot.

    Returns:
        A renderable ``FacetChart``.

    Raises:
        SchemaValidationError: If the composed specification is invalid when serialized.

    Example:
        >>> facet(Chart().mark_point(), facet=core.FacetFieldDef(field="group"))
    """
    properties = {
        "facet": facet,
        "assembly": assembly,
        "axes": axes,
        "background": background,
        "baseUrl": baseUrl,
        "columns": columns,
        "config": config,
        "cursor": cursor,
        "data": data,
        "datasets": datasets,
        "description": description,
        "domainInert": domainInert,
        "encoding": encoding,
        "genome": genome,
        "genomes": genomes,
        "height": height,
        "legends": legends,
        "name": name,
        "overhang": overhang,
        "padding": padding,
        "params": params,
        "resolve": resolve,
        "scales": scales,
        "spacing": spacing,
        "templates": templates,
        "theme": theme,
        "title": title,
        "transform": transform,
        "viewportHeight": viewportHeight,
        "viewportWidth": viewportWidth,
        "visible": visible,
        "width": width,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.chart import FacetChart

    return FacetChart(spec=cast(Any, spec), **defined)


def surround(
    spec: TopLevelSpec | ImportedView,
    *,
    surround: core.SurroundSides | dict[str, Any],
    assembly: str | UndefinedType = Undefined,
    background: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseUrl: str | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    cursor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    data: Any | UndefinedType = Undefined,
    datasets: dict[str, Any] | UndefinedType = Undefined,
    description: str | Sequence[str] | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    encoding: core.Encoding | EncodingKwds | UndefinedType = Undefined,
    genome: core.UrlGenomeConfig
    | dict[str, Any]
    | core.InlineGenomeConfig
    | core.GenomeConfigBase
    | UndefinedType = Undefined,
    genomes: dict[str, Any] | UndefinedType = Undefined,
    height: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    legends: LegendsKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    overhang: core.OverhangConfig | dict[str, Any] | UndefinedType = Undefined,
    padding: core.Paddings | PaddingsKwds | float | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | UndefinedType = Undefined,
    resolve: ResolveKwds | UndefinedType = Undefined,
    scales: ScalesKwds | UndefinedType = Undefined,
    spacing: float | UndefinedType = Undefined,
    templates: dict[str, Any] | UndefinedType = Undefined,
    theme: BuiltInThemeName_T
    | Sequence[BuiltInThemeName_T]
    | UndefinedType = Undefined,
    title: str | core.Title | TitleKwds | UndefinedType = Undefined,
    transform: Sequence[
        core.IndexDendrogramParams
        | dict[str, Any]
        | core.SiblingOrderedDendrogramParams
        | core.ExplicitlyOrderedDendrogramParams
        | core.AlignmentMismatchesParams
        | core.AggregateParams
        | core.CollectParams
        | core.ValuesParams
        | core.BranchParams
        | core.PublishParams
        | core.CoverageParams
        | core.CategoricalCoverageParams
        | core.CoordinateLookupParams
        | core.CrossParams
        | core.Displace1DParams
        | core.Displace2DParams
        | core.FlattenDelimitedParams
        | core.FormulaParams
        | core.LookupParams
        | core.ExprFilterParams
        | core.SelectionFilterParams
        | core.AxisLabelLayoutParams
        | core.FilterScoredLabelsParams
        | core.FlattenParams
        | core.FlattenCompressedExonsParams
        | core.FlattenCigarParams
        | core.FlattenSequenceParams
        | core.IdentifierParams
        | core.JoinAggregateParams
        | core.LinearizeGenomicCoordinateParams
        | core.MeasureTextParams
        | core.TruncateTextParams
        | core.PackLegendLabelsParams
        | core.MergeFacetsParams
        | core.PileupParams
        | core.ProjectFieldsParams
        | core.ProjectExcludeParams
        | core.RegexExtractParams
        | core.RegexFoldParams
        | core.SampleParams
        | core.SetIntersectionParams
        | core.StackParams
        | core.WindowParams
    ]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    width: core.SizeDef
    | SizeDefKwds
    | float
    | core.Step
    | StepKwds
    | core.ExprRef
    | dict[str, Any]
    | Literal["container"]
    | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> SurroundChart:
    """Return a surround composition of the given charts.

    Args:
        surround (SurroundSides | dict[str, Any]): Optional top, right, bottom, and left groups. Each accepts an array of plots or an object with ``views`` and shared view settings. Top/bottom plots share the center's x scale; left/right plots share its y scale.
        assembly (str): Default assembly for locus scales that do not define ``scale.assembly``. Can reference either a key in ``genomes`` or a built-in assembly name.
        background (str | ExprRef | dict[str, Any]): Background color of the canvas. Expressions use the root parameter scope and update the canvas and default export background when dependencies change. An expression resolving to ``null`` makes the canvas transparent; exports use white unless their background is explicitly set to ``null``.
        baseUrl (str): The base URL for relative URL data sources and URL imports. The base URLs are inherited in the view hierarchy unless overridden with this property. By default, the top-level view's base URL equals to the visualization specification's base URL.
        config (GenomeSpyConfig | GenomeSpyConfigKwds): Configures defaults for this view subtree. Properties in child views override properties inherited from ancestors.
        cursor (str | ExprRef | dict[str, Any]): Mouse cursor shown while the pointer is inside the view. The deepest matching cursor wins: mark cursor first, then the pointed view, then ancestor views outward toward the root. __Default value:__ browser default
        data (Any): Specifies a data source. If omitted, the data source is inherited from the parent view.
        datasets (dict[str, Any]): Named datasets available to this view and its descendants. A descendant declaration with the same name shadows this declaration. Declare named data here to establish reliable lexical scope and enable scoped runtime updates.
        description (str | Sequence[str]): A description of the view. Can be used for documentation. The description of the top-level view is shown in the toolbar of the GenomeSpy App.
        domainInert (bool): If true, this view and its descendants do not contribute to scale domains. Child views inherit this flag automatically. **Default value:** ``false``
        encoding (Encoding | EncodingKwds): Specifies how data are encoded using the visual channels.
        genome (UrlGenomeConfig | dict[str, Any] | InlineGenomeConfig | GenomeConfigBase): Schema-defined ``genome`` property.
        genomes (dict[str, Any]): Named genome assembly definitions. Each object key is the assembly name.
        height (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Height of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default value:** ``"container"``
        legends (LegendsKwds): Defines properties for legend resolutions used by this view subtree. Use this when a composed view shares a legend across child views and the legend settings belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error.
        name (str): An explicit name used to address the view. It is recommended to keep names unique among siblings. In the App (where view state is bookmarkable), the name must be unique within its import scope for views with configurable visibility, etc.
        overhang (OverhangConfig | dict[str, Any]): Controls whether external overhang on each edge reserves layout space. Setting an edge to false lets axes, titles, legends, or custom view overhang overlap nearby content while remaining visible. **Default value:** all edges reserve overhang
        padding (Paddings | PaddingsKwds | float): Padding applied to the view. Accepts either a number representing pixels or an object specifying separate paddings for each edge. Examples: - ``padding: 10`` - ``padding: { top: 10, right: 20, bottom: 10, left: 20 }`` **Default value:** ``0``
        params (Sequence[PlainValueParameter | dict[str, Any] | TransitionedValueParameter | PlainExprParameter | TransitionedExprParameter | DebouncedExprParameter | PositionalIntervalSelectionParameter | GradientIntervalSelectionParameterColor | GradientIntervalSelectionParameterFill | GradientIntervalSelectionParameterStroke | RecordSelectionParameter | CategorySelectionParameterX | CategorySelectionParameterY | CategorySelectionParameterColor | CategorySelectionParameterFill | CategorySelectionParameterStroke | CategorySelectionParameterShape | RulerParameter]): Dynamic variables that parameterize a visualization.
        resolve (ResolveKwds): Specifies how scales, axes, and legends are resolved in the view hierarchy. If legend resolution is not configured explicitly, it follows the corresponding scale resolution.
        scales (ScalesKwds): Defines properties for scale resolutions used by this view subtree. A scale declaration does not create an axis; declare the corresponding ``axes`` property when an axis is needed without a positional encoding. Use this when a composed view shares a scale across child views and the scale settings, such as the visible domain, belong to the composed view rather than an individual encoding. An ancestor declaration shadows the whole declaration of a descendant that targets the same resolution. Declarations in separate sibling subtrees are ambiguous and cause an error. Expression references in these scale properties use this view's parameter scope and can access parameters declared here or on ancestors.
        spacing (float): Gap between the center and each side, in pixels. __Default value:__ ``10``
        templates (dict[str, Any]): Schema-defined ``templates`` property.
        theme (BuiltInThemeName_T | Sequence[BuiltInThemeName_T]): Selects built-in theme preset(s) for the whole visualization.
        title (str | Title | TitleKwds): View title.
        transform (Sequence[IndexDendrogramParams | dict[str, Any] | SiblingOrderedDendrogramParams | ExplicitlyOrderedDendrogramParams | AlignmentMismatchesParams | AggregateParams | CollectParams | ValuesParams | BranchParams | PublishParams | CoverageParams | CategoricalCoverageParams | CoordinateLookupParams | CrossParams | Displace1DParams | Displace2DParams | FlattenDelimitedParams | FormulaParams | LookupParams | ExprFilterParams | SelectionFilterParams | AxisLabelLayoutParams | FilterScoredLabelsParams | FlattenParams | FlattenCompressedExonsParams | FlattenCigarParams | FlattenSequenceParams | IdentifierParams | JoinAggregateParams | LinearizeGenomicCoordinateParams | MeasureTextParams | TruncateTextParams | PackLegendLabelsParams | MergeFacetsParams | PileupParams | ProjectFieldsParams | ProjectExcludeParams | RegexExtractParams | RegexFoldParams | SampleParams | SetIntersectionParams | StackParams | WindowParams]): An array of transformations applied to the data before visual encoding.
        visible (bool | ExprRef | dict[str, Any]): The default visibility of the view. An invisible view is removed from the layout and not rendered. For context, see toggleable view visibility. **Default:** ``true``
        width (SizeDef | SizeDefKwds | float | Step | StepKwds | ExprRef | dict[str, Any] | Literal['container']): Width of the view. If a number, it is interpreted as pixels. If an expression reference is provided, it must resolve to a number or ``"container"``. Check child sizing for details. **Default:** ``"container"``
        zindex (float): Z-order among sibling views in a composition. Higher values render later. Views with equal values render in declaration order. This does not affect layout order. __Default value:__ ``0``
        spec: Central or repeated plot.

    Returns:
        A renderable ``SurroundChart``.

    Raises:
        SchemaValidationError: If the composed specification is invalid when serialized.

    Example:
        >>> surround(Chart().mark_point(), surround=core.SurroundSides())
    """
    properties = {
        "surround": surround,
        "assembly": assembly,
        "background": background,
        "baseUrl": baseUrl,
        "config": config,
        "cursor": cursor,
        "data": data,
        "datasets": datasets,
        "description": description,
        "domainInert": domainInert,
        "encoding": encoding,
        "genome": genome,
        "genomes": genomes,
        "height": height,
        "legends": legends,
        "name": name,
        "overhang": overhang,
        "padding": padding,
        "params": params,
        "resolve": resolve,
        "scales": scales,
        "spacing": spacing,
        "templates": templates,
        "theme": theme,
        "title": title,
        "transform": transform,
        "visible": visible,
        "width": width,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.chart import SurroundChart

    return SurroundChart(spec=cast(Any, spec), **defined)


def import_view(
    *,
    url: str | UndefinedType = Undefined,
    template: str | UndefinedType = Undefined,
    config: core.GenomeSpyConfig | GenomeSpyConfigKwds | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    params: Sequence[
        core.PlainValueParameter
        | dict[str, Any]
        | core.TransitionedValueParameter
        | core.PlainExprParameter
        | core.TransitionedExprParameter
        | core.DebouncedExprParameter
        | core.PositionalIntervalSelectionParameter
        | core.GradientIntervalSelectionParameterColor
        | core.GradientIntervalSelectionParameterFill
        | core.GradientIntervalSelectionParameterStroke
        | core.RecordSelectionParameter
        | core.CategorySelectionParameterX
        | core.CategorySelectionParameterY
        | core.CategorySelectionParameterColor
        | core.CategorySelectionParameterFill
        | core.CategorySelectionParameterStroke
        | core.CategorySelectionParameterShape
        | core.RulerParameter
    ]
    | dict[str, Any]
    | UndefinedType = Undefined,
    visible: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> ImportedView:
    """Create an imported child view from a URL or template."""
    if (url is Undefined) == (template is Undefined):
        raise ValueError("Specify exactly one of url or template.")
    properties = {
        "config": config,
        "name": name,
        "params": params,
        "visible": visible,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    import_definition = {"url": url} if url is not Undefined else {"template": template}
    from genome_spy.chart import ImportedView

    return ImportedView(import_=import_definition, **defined)


__all__ = [
    "layer",
    "hconcat",
    "vconcat",
    "concat",
    "multiscale",
    "facet",
    "surround",
    "import_view",
]
