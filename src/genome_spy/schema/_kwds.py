"""Generated from the GenomeSpy JSON Schema. Do not edit by hand."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TYPE_CHECKING, TypedDict, Any, Literal

from genome_spy.schema._typing import (
    Align_T,
    AxisOrient_T,
    AxisPlacement_T,
    Baseline_T,
    DomEventType_T,
    Field_T,
    FontStyle_T,
    FontWeight_T,
    LegendDirection_T,
    LegendOrient_T,
    LegendTitleOrient_T,
    PrimaryPositionalChannel_T,
    RulerClear_T,
    RulerDisplay_T,
    RulerEventType_T,
    RulerExtent_T,
    RulerSnap_T,
    RulerSource_T,
    ScalarDomain_T,
    Scalar_T,
    ScaleInterpolate_T,
    ScaleType_T,
    SortOrder_T,
    StrokeAlign_T,
    TitleAnchor_T,
    TitleFrame_T,
    TitleOrient_T,
)

if TYPE_CHECKING:
    from genome_spy.schema.core import (
        ArrowConfig,
        AxisConfig,
        ChromPosDef,
        ChromosomalLocus,
        DirectionDef,
        ExprDef,
        ExprRef,
        FacetHeader,
        FieldDefWithoutScale,
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeForShapeStringNull,
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber,
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeStringNull,
        FieldOrDatumDefWithConditionScaleDatumDefNumber,
        FieldOrDatumDefWithConditionScaleDatumDefStringNull,
        GenomeAxis,
        HandledTooltip,
        InlineGenomeDefinition,
        Legend,
        LegendConfig,
        LegendLayout,
        LerpTransition,
        LinkConfig,
        MarkConfig,
        MarkPropExprDef,
        MarkPropExprDefType,
        MarkPropExprDefTypeForShape,
        OrderDef,
        Parse,
        PointConfig,
        Position2Def,
        PositionDatumDef,
        PositionExprDef,
        PositionFieldDef,
        RangeConfig,
        RasterDimensionDef,
        RectConfig,
        RuleConfig,
        RulerConfig,
        RulerEventConfig,
        RulerInitMapping,
        RulerMarkConfig,
        Scale,
        ScaleConfig,
        ScaleInterpolateParams,
        SchemeParams,
        SecondaryOffsetDef,
        SelectionDomainRef,
        SemanticZoomFractions,
        Step,
        StringDatumDef,
        StringFieldDef,
        TextConfig,
        TickConfig,
        TitleConfig,
        UrlGenomeDefinition,
        ValueDefNumber,
        ValueDefString,
        ValueDefWithConditionNumberType,
        ValueDefWithConditionStringNullType,
        ValueDefWithConditionStringNullTypeForShape,
        ViewConfig,
        ViewportDomainRef,
        ZoomParams,
    )


class AxisKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Axis`` mappings."""

    domain: bool
    domainCap: Literal["butt", "round", "square"]
    domainColor: str | ExprRef | dict[str, Any]
    domainDash: Sequence[float]
    domainDashOffset: float
    domainWidth: float
    extraValues: Sequence[float]
    format: str
    grid: bool
    gridCap: Literal["butt", "round", "square"]
    gridColor: str | ExprRef | dict[str, Any]
    gridDash: Sequence[float]
    gridDashOffset: float
    gridOpacity: float
    gridWidth: float
    labelAlign: Align_T
    labelAngle: float
    labelBaseline: Baseline_T
    labelColor: str | ExprRef | dict[str, Any]
    labelFlush: bool | float
    labelFlushOffset: float
    labelFont: str
    labelFontSize: float
    labelFontStyle: FontStyle_T
    labelFontWeight: FontWeight_T
    labelLimit: float
    labelOverlap: bool | Literal["parity"] | Literal["greedy"]
    labelPadding: float
    labelSeparation: float
    labelSqueeze: bool
    labels: bool
    maxExtent: float
    minExtent: float
    offset: float
    orient: AxisOrient_T
    placement: AxisPlacement_T
    style: str | Sequence[str] | None
    tickCap: Literal["butt", "round", "square"]
    tickColor: str | ExprRef | dict[str, Any]
    tickCount: float | ExprRef | dict[str, Any]
    tickDash: Sequence[float]
    tickDashOffset: float
    tickEndpoints: bool | Literal["only"]
    tickMinStep: float
    tickSize: float
    tickWidth: float
    ticks: bool
    title: str | None
    titleColor: str | ExprRef | dict[str, Any]
    titleFit: Literal["point", "range"]
    titleFont: str
    titleFontSize: float
    titleFontStyle: FontStyle_T
    titleFontWeight: FontWeight_T
    titleOpacity: float
    titlePadding: float
    values: Sequence[Any]
    zindex: float


class AxisConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``AxisConfig`` mappings."""

    chromGrid: bool
    chromGridCap: Literal["butt", "round", "square"]
    chromGridColor: str | ExprRef | dict[str, Any]
    chromGridDash: Sequence[float]
    chromGridDashOffset: float
    chromGridFillEven: str | ExprRef | dict[str, Any]
    chromGridFillOdd: str | ExprRef | dict[str, Any]
    chromGridOpacity: float
    chromGridWidth: float
    chromLabelAlign: Align_T
    chromLabelColor: str | ExprRef | dict[str, Any]
    chromLabelFont: str
    chromLabelFontSize: float
    chromLabelFontStyle: FontStyle_T
    chromLabelFontWeight: FontWeight_T
    chromLabelPadding: float
    chromLabels: bool
    chromTickColor: str | ExprRef | dict[str, Any]
    chromTickDash: Sequence[float]
    chromTickDashOffset: float
    chromTickSize: float
    chromTickWidth: float
    chromTicks: bool
    domain: bool
    domainCap: Literal["butt", "round", "square"]
    domainColor: str | ExprRef | dict[str, Any]
    domainDash: Sequence[float]
    domainDashOffset: float
    domainWidth: float
    extraValues: Sequence[float]
    format: str
    grid: bool
    gridCap: Literal["butt", "round", "square"]
    gridColor: str | ExprRef | dict[str, Any]
    gridDash: Sequence[float]
    gridDashOffset: float
    gridOpacity: float
    gridWidth: float
    labelAlign: Align_T
    labelAngle: float
    labelBaseline: Baseline_T
    labelColor: str | ExprRef | dict[str, Any]
    labelFlush: bool | float
    labelFlushOffset: float
    labelFont: str
    labelFontSize: float
    labelFontStyle: FontStyle_T
    labelFontWeight: FontWeight_T
    labelLimit: float
    labelOverlap: bool | Literal["parity"] | Literal["greedy"]
    labelPadding: float
    labelSeparation: float
    labelSqueeze: bool
    labels: bool
    maxExtent: float
    minExtent: float
    offset: float
    orient: AxisOrient_T
    placement: AxisPlacement_T
    style: str | Sequence[str] | None
    tickCap: Literal["butt", "round", "square"]
    tickColor: str | ExprRef | dict[str, Any]
    tickCount: float | ExprRef | dict[str, Any]
    tickDash: Sequence[float]
    tickDashOffset: float
    tickEndpoints: bool | Literal["only"]
    tickMinStep: float
    tickSize: float
    tickWidth: float
    ticks: bool
    title: str | None
    titleColor: str | ExprRef | dict[str, Any]
    titleFit: Literal["point", "range"]
    titleFont: str
    titleFontSize: float
    titleFontStyle: FontStyle_T
    titleFontWeight: FontWeight_T
    titleOpacity: float
    titlePadding: float
    values: Sequence[Any]
    zindex: float


class BindCheckboxKwds(TypedDict, total=False):
    """TypedDict helper for raw ``BindCheckbox`` mappings."""

    debounce: float
    description: str
    input: Literal["checkbox"]
    name: str


class BindInputKwds(TypedDict, total=False):
    """TypedDict helper for raw ``BindInput`` mappings."""

    autocomplete: str
    debounce: float
    description: str
    input: Literal["text", "number", "color"]
    name: str
    placeholder: str


class BindRadioSelectKwds(TypedDict, total=False):
    """TypedDict helper for raw ``BindRadioSelect`` mappings."""

    debounce: float
    description: str
    input: Literal["radio", "select"]
    labels: Sequence[str]
    name: str
    options: Sequence[Any]


class BindRangeKwds(TypedDict, total=False):
    """TypedDict helper for raw ``BindRange`` mappings."""

    debounce: float
    description: str
    input: Literal["range"]
    max: float
    min: float
    name: str
    step: float


class CompareParamsKwds(TypedDict, total=False):
    """TypedDict helper for raw ``CompareParams`` mappings."""

    field: Sequence[Field_T] | Field_T
    order: Sequence[SortOrder_T] | SortOrder_T


class DataFormatKwds(TypedDict, total=False):
    """TypedDict helper for raw ``DataFormat`` mappings."""

    columns: Sequence[str]
    delimiter: str
    parse: Parse | ParseKwds | None
    property: str
    type: str


class DynamicOpacityKwds(TypedDict, total=False):
    """TypedDict helper for raw ``DynamicOpacity`` mappings."""

    channel: PrimaryPositionalChannel_T | Literal["auto"]
    unitsPerPixel: Sequence[float | ExprRef | dict[str, Any]]
    values: Sequence[float]


class EncodingKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Encoding`` mappings."""

    angle: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
    )
    color: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeStringNull
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefStringNull
        | MarkPropExprDefType
        | ValueDefWithConditionStringNullType
    )
    direction: DirectionDef | dict[str, Any]
    dx: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
        | MarkPropExprDef
    )
    dy: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
        | MarkPropExprDef
    )
    fill: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeStringNull
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefStringNull
        | MarkPropExprDefType
        | ValueDefWithConditionStringNullType
    )
    fillOpacity: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
    )
    key: (
        FieldDefWithoutScale
        | dict[str, Any]
        | Sequence[FieldDefWithoutScale | dict[str, Any]]
    )
    opacity: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
    )
    order: OrderDef | dict[str, Any]
    sample: FieldDefWithoutScale | dict[str, Any]
    search: (
        FieldDefWithoutScale
        | dict[str, Any]
        | Sequence[FieldDefWithoutScale | dict[str, Any]]
    )
    semanticScore: dict[str, Any]
    shape: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeForShapeStringNull
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefStringNull
        | MarkPropExprDefTypeForShape
        | ValueDefWithConditionStringNullTypeForShape
    )
    size: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
    )
    stroke: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeStringNull
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefStringNull
        | MarkPropExprDefType
        | ValueDefWithConditionStringNullType
    )
    strokeOpacity: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
    )
    strokeWidth: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
    )
    text: StringFieldDef | dict[str, Any] | StringDatumDef | ExprDef | ValueDefString
    tooltip: (
        StringFieldDef
        | dict[str, Any]
        | StringDatumDef
        | ExprDef
        | ValueDefString
        | Sequence[
            StringFieldDef | dict[str, Any] | StringDatumDef | ExprDef | ValueDefString
        ]
        | None
    )
    uniqueId: FieldDefWithoutScale | dict[str, Any]
    x: dict[str, Any] | None
    x2: Position2Def | dict[str, Any] | None
    x2Offset: SecondaryOffsetDef | dict[str, Any] | None
    xOffset: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
        | MarkPropExprDef
        | None
    )
    y: (
        PositionFieldDef
        | dict[str, Any]
        | RasterDimensionDef
        | ChromPosDef
        | PositionDatumDef
        | PositionExprDef
        | ValueDefNumber
        | None
    )
    y2: Position2Def | dict[str, Any] | None
    y2Offset: SecondaryOffsetDef | dict[str, Any] | None
    yOffset: (
        FieldOrDatumDefWithConditionMarkPropFieldDefTypeNumber
        | dict[str, Any]
        | FieldOrDatumDefWithConditionScaleDatumDefNumber
        | MarkPropExprDefType
        | ValueDefWithConditionNumberType
        | MarkPropExprDef
        | None
    )


class EventConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``EventConfig`` mappings."""

    filter: str
    type: DomEventType_T


class GenomeAxisKwds(TypedDict, total=False):
    """TypedDict helper for raw ``GenomeAxis`` mappings."""

    chromGrid: bool
    chromGridCap: Literal["butt", "round", "square"]
    chromGridColor: str | ExprRef | dict[str, Any]
    chromGridDash: Sequence[float]
    chromGridDashOffset: float
    chromGridFillEven: str | ExprRef | dict[str, Any]
    chromGridFillOdd: str | ExprRef | dict[str, Any]
    chromGridOpacity: float
    chromGridWidth: float
    chromLabelAlign: Align_T
    chromLabelColor: str | ExprRef | dict[str, Any]
    chromLabelFont: str
    chromLabelFontSize: float
    chromLabelFontStyle: FontStyle_T
    chromLabelFontWeight: FontWeight_T
    chromLabelPadding: float
    chromLabels: bool
    chromTickColor: str | ExprRef | dict[str, Any]
    chromTickDash: Sequence[float]
    chromTickDashOffset: float
    chromTickSize: float
    chromTickWidth: float
    chromTicks: bool
    domain: bool
    domainCap: Literal["butt", "round", "square"]
    domainColor: str | ExprRef | dict[str, Any]
    domainDash: Sequence[float]
    domainDashOffset: float
    domainWidth: float
    extraValues: Sequence[float]
    format: str
    grid: bool
    gridCap: Literal["butt", "round", "square"]
    gridColor: str | ExprRef | dict[str, Any]
    gridDash: Sequence[float]
    gridDashOffset: float
    gridOpacity: float
    gridWidth: float
    labelAlign: Align_T
    labelAngle: float
    labelBaseline: Baseline_T
    labelColor: str | ExprRef | dict[str, Any]
    labelFlush: bool | float
    labelFlushOffset: float
    labelFont: str
    labelFontSize: float
    labelFontStyle: FontStyle_T
    labelFontWeight: FontWeight_T
    labelLimit: float
    labelOverlap: bool | Literal["parity"] | Literal["greedy"]
    labelPadding: float
    labelSeparation: float
    labelSqueeze: bool
    labels: bool
    maxExtent: float
    minExtent: float
    offset: float
    orient: AxisOrient_T
    placement: AxisPlacement_T
    style: str | Sequence[str] | None
    tickCap: Literal["butt", "round", "square"]
    tickColor: str | ExprRef | dict[str, Any]
    tickCount: float | ExprRef | dict[str, Any]
    tickDash: Sequence[float]
    tickDashOffset: float
    tickEndpoints: bool | Literal["only"]
    tickMinStep: float
    tickSize: float
    tickWidth: float
    ticks: bool
    title: str | None
    titleColor: str | ExprRef | dict[str, Any]
    titleFit: Literal["point", "range"]
    titleFont: str
    titleFontSize: float
    titleFontStyle: FontStyle_T
    titleFontWeight: FontWeight_T
    titleOpacity: float
    titlePadding: float
    values: Sequence[Any]
    zindex: float


class GenomeSpyConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``GenomeSpyConfig`` mappings."""

    arrow: ArrowConfig | dict[str, Any]
    axis: AxisConfig | AxisConfigKwds
    axisBottom: AxisConfig | AxisConfigKwds
    axisIndex: AxisConfig | AxisConfigKwds
    axisLeft: AxisConfig | AxisConfigKwds
    axisLocus: AxisConfig | AxisConfigKwds
    axisNominal: AxisConfig | AxisConfigKwds
    axisOrdinal: AxisConfig | AxisConfigKwds
    axisQuantitative: AxisConfig | AxisConfigKwds
    axisRight: AxisConfig | AxisConfigKwds
    axisTop: AxisConfig | AxisConfigKwds
    axisX: AxisConfig | AxisConfigKwds
    axisY: AxisConfig | AxisConfigKwds
    header: FacetHeader | dict[str, Any]
    headerColumn: FacetHeader | dict[str, Any]
    headerRow: FacetHeader | dict[str, Any]
    legend: LegendConfig | LegendConfigKwds
    legendTrack: LegendConfig | LegendConfigKwds
    link: LinkConfig | LinkConfigKwds
    mark: MarkConfig | MarkConfigKwds
    point: PointConfig | PointConfigKwds
    range: RangeConfig | RangeConfigKwds
    raster: dict[str, Any]
    rect: RectConfig | RectConfigKwds
    rule: RuleConfig | RuleConfigKwds
    scale: ScaleConfig | ScaleConfigKwds
    style: dict[str, Any]
    text: TextConfig | TextConfigKwds
    tick: TickConfig | dict[str, Any]
    title: TitleConfig | TitleConfigKwds
    view: ViewConfig | ViewConfigKwds


class HandledTooltipKwds(TypedDict, total=False):
    """TypedDict helper for raw ``HandledTooltip`` mappings."""

    handler: str
    params: dict[str, Any]


class LegendKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Legend`` mappings."""

    backgroundFill: str | ExprRef | dict[str, Any]
    backgroundFillOpacity: float
    backgroundStroke: str | ExprRef | dict[str, Any]
    backgroundStrokeOpacity: float
    backgroundStrokeWidth: float
    columns: float
    direction: LegendDirection_T
    gradientLength: float
    gradientOpacity: float
    gradientStrokeColor: str | ExprRef | dict[str, Any]
    gradientStrokeWidth: float
    gradientThickness: float
    labelLimit: float
    offset: float
    orient: LegendOrient_T | ExprRef | dict[str, Any]
    padding: float
    selectionLabel: bool
    style: str | Sequence[str] | None
    symbolFillColor: str | ExprRef | dict[str, Any]
    symbolOpacity: float | ExprRef | dict[str, Any]
    symbolSize: float
    symbolStrokeColor: str | ExprRef | dict[str, Any]
    symbolStrokeWidth: float
    symbolType: str
    tickCount: float
    title: str | None
    titleAlign: Align_T
    titleAnchor: TitleAnchor_T
    titleOrient: LegendTitleOrient_T
    values: Sequence[str | float | bool]


class LegendConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``LegendConfig`` mappings."""

    backgroundFill: str | ExprRef | dict[str, Any]
    backgroundFillOpacity: float
    backgroundStroke: str | ExprRef | dict[str, Any]
    backgroundStrokeOpacity: float
    backgroundStrokeWidth: float
    columnPadding: float
    columns: float
    direction: LegendDirection_T
    disable: bool | ExprRef | dict[str, Any]
    gradientLength: float
    gradientOpacity: float
    gradientStrokeColor: str | ExprRef | dict[str, Any]
    gradientStrokeWidth: float
    gradientThickness: float
    labelAlign: Align_T
    labelBaseline: Baseline_T
    labelColor: str | ExprRef | dict[str, Any]
    labelFont: str
    labelFontSize: float
    labelFontStyle: FontStyle_T
    labelFontWeight: FontWeight_T
    labelLimit: float
    labelOffset: float
    layout: LegendLayout | dict[str, Any]
    offset: float
    orient: LegendOrient_T | ExprRef | dict[str, Any]
    padding: float
    rowPadding: float
    selectionLabel: bool
    spacing: float
    style: str | Sequence[str] | None
    symbolBaseFillColor: str | ExprRef | dict[str, Any]
    symbolBaseStrokeColor: str | ExprRef | dict[str, Any]
    symbolFillColor: str | ExprRef | dict[str, Any]
    symbolOffset: float
    symbolOpacity: float | ExprRef | dict[str, Any]
    symbolSize: float
    symbolStrokeColor: str | ExprRef | dict[str, Any]
    symbolStrokeWidth: float
    symbolType: str
    tickCount: float
    title: str | None
    titleAlign: Align_T
    titleAnchor: TitleAnchor_T
    titleColor: str | ExprRef | dict[str, Any]
    titleFont: str
    titleFontSize: float
    titleFontStyle: FontStyle_T
    titleFontWeight: FontWeight_T
    titleLimit: float
    titleOrient: LegendTitleOrient_T
    titlePadding: float
    values: Sequence[str | float | bool]


class LinkConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``LinkConfig`` mappings."""

    arcFadingDistance: Sequence[float] | Literal[False] | ExprRef | dict[str, Any]
    arcHeightFactor: float | ExprRef | dict[str, Any]
    buildIndex: bool
    clamp: bool | Literal["x"] | Literal["y"]
    clampApex: bool | ExprRef | dict[str, Any]
    clip: bool | Literal["x"] | Literal["y"] | Literal["never"]
    color: str | ExprRef | dict[str, Any]
    cullByVisibleRange: bool | Literal["x"] | Literal["y"]
    cursor: str | ExprRef | dict[str, Any]
    linkShape: (
        Literal["arc"]
        | Literal["diagonal"]
        | Literal["line"]
        | Literal["dome"]
        | Literal["orthogonal"]
        | ExprRef
        | dict[str, Any]
    )
    maxChordLength: float | ExprRef | dict[str, Any]
    minArcHeight: float | ExprRef | dict[str, Any]
    minPickingSize: float | ExprRef | dict[str, Any]
    noFadingOnPointSelection: bool | ExprRef | dict[str, Any]
    noFadingOnSecondPass: bool | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    orient: Literal["vertical"] | Literal["horizontal"] | ExprRef | dict[str, Any]
    segments: float | ExprRef | dict[str, Any]
    size: float | ExprRef | dict[str, Any]
    style: str | Sequence[str]
    tooltip: HandledTooltip | HandledTooltipKwds | None | Literal[False]
    x: float | ExprRef | dict[str, Any]
    x2: float | ExprRef | dict[str, Any]
    x2Offset: float | ExprRef | dict[str, Any]
    xOffset: float | ExprRef | dict[str, Any]
    y: float | ExprRef | dict[str, Any]
    y2: float | ExprRef | dict[str, Any]
    y2Offset: float | ExprRef | dict[str, Any]
    yOffset: float | ExprRef | dict[str, Any]


class MarkConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``MarkConfig`` mappings."""

    buildIndex: bool
    clamp: bool | Literal["x"] | Literal["y"]
    clip: bool | Literal["x"] | Literal["y"] | Literal["never"]
    color: str | ExprRef | dict[str, Any]
    cullByVisibleRange: bool | Literal["x"] | Literal["y"]
    cursor: str | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    style: str | Sequence[str]
    tooltip: HandledTooltip | HandledTooltipKwds | None | Literal[False]
    x: float | ExprRef | dict[str, Any]
    x2Offset: float | ExprRef | dict[str, Any]
    xOffset: float | ExprRef | dict[str, Any]
    y: float | ExprRef | dict[str, Any]
    y2Offset: float | ExprRef | dict[str, Any]
    yOffset: float | ExprRef | dict[str, Any]


class PaddingsKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Paddings`` mappings."""

    bottom: float
    left: float
    right: float
    top: float


class ParameterKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Parameter`` mappings."""

    bind: Literal["legend"]
    debounce: float
    description: str
    expr: str
    name: str
    persist: bool
    push: Literal["outer"]
    ruler: RulerConfig | RulerConfigKwds
    select: dict[str, Any]
    transition: LerpTransition | dict[str, Any]
    value: RulerInitMapping | dict[str, Any]


class ParseKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Parse`` mappings."""

    pass


class PointConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``PointConfig`` mappings."""

    angle: float | ExprRef | dict[str, Any]
    buildIndex: bool
    clamp: bool | Literal["x"] | Literal["y"]
    clip: bool | Literal["x"] | Literal["y"] | Literal["never"]
    color: str | ExprRef | dict[str, Any]
    cullByVisibleRange: bool | Literal["x"] | Literal["y"]
    cursor: str | ExprRef | dict[str, Any]
    dx: float | ExprRef | dict[str, Any]
    dy: float | ExprRef | dict[str, Any]
    fill: str | ExprRef | dict[str, Any]
    fillGradientStrength: float | ExprRef | dict[str, Any]
    fillOpacity: float | ExprRef | dict[str, Any]
    filled: bool
    geometricZoomBound: float
    inwardStroke: bool | ExprRef | dict[str, Any]
    minPickingSize: float | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    sampleFacetPadding: float
    semanticScore: float | ExprRef | dict[str, Any]
    semanticZoomFraction: float | ExprRef | dict[str, Any] | SemanticZoomFractions
    shape: str | ExprRef | dict[str, Any]
    size: float | ExprRef | dict[str, Any]
    stroke: str | ExprRef | dict[str, Any]
    strokeAlign: StrokeAlign_T | ExprRef | dict[str, Any]
    strokeOpacity: float | ExprRef | dict[str, Any]
    strokeWidth: float | ExprRef | dict[str, Any]
    style: str | Sequence[str]
    tooltip: HandledTooltip | HandledTooltipKwds | None | Literal[False]
    x: float | ExprRef | dict[str, Any]
    x2Offset: float | ExprRef | dict[str, Any]
    xOffset: float | ExprRef | dict[str, Any]
    y: float | ExprRef | dict[str, Any]
    y2Offset: float | ExprRef | dict[str, Any]
    yOffset: float | ExprRef | dict[str, Any]


class RangeConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``RangeConfig`` mappings."""

    angle: Sequence[float]
    diverging: str | SchemeParams | SchemeParamsKwds
    heatmap: str | SchemeParams | SchemeParamsKwds
    ramp: str | SchemeParams | SchemeParamsKwds
    shape: Sequence[str]
    size: Sequence[float]


class RectConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``RectConfig`` mappings."""

    buildIndex: bool
    clamp: bool | Literal["x"] | Literal["y"]
    clip: bool | Literal["x"] | Literal["y"] | Literal["never"]
    color: str | ExprRef | dict[str, Any]
    cornerRadius: float | ExprRef | dict[str, Any]
    cornerRadiusBottomLeft: float | ExprRef | dict[str, Any]
    cornerRadiusBottomRight: float | ExprRef | dict[str, Any]
    cornerRadiusTopLeft: float | ExprRef | dict[str, Any]
    cornerRadiusTopRight: float | ExprRef | dict[str, Any]
    cullByVisibleRange: bool | Literal["x"] | Literal["y"]
    cursor: str | ExprRef | dict[str, Any]
    fill: str | ExprRef | dict[str, Any]
    fillOpacity: float | ExprRef | dict[str, Any]
    filled: bool
    hatch: (
        Literal["none"]
        | Literal["diagonal"]
        | Literal["antiDiagonal"]
        | Literal["cross"]
        | Literal["vertical"]
        | Literal["horizontal"]
        | Literal["grid"]
        | Literal["dots"]
        | Literal["rings"]
        | Literal["ringsLarge"]
        | ExprRef
        | dict[str, Any]
    )
    minHeight: float | ExprRef | dict[str, Any]
    minOpacity: float | ExprRef | dict[str, Any]
    minWidth: float | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    shadowBlur: float | ExprRef | dict[str, Any]
    shadowColor: str | ExprRef | dict[str, Any]
    shadowOffsetX: float | ExprRef | dict[str, Any]
    shadowOffsetY: float | ExprRef | dict[str, Any]
    shadowOpacity: float | ExprRef | dict[str, Any]
    stroke: str | ExprRef | dict[str, Any]
    strokeOpacity: float | ExprRef | dict[str, Any]
    strokeWidth: float | ExprRef | dict[str, Any]
    style: str | Sequence[str]
    tooltip: HandledTooltip | HandledTooltipKwds | None | Literal[False]
    x: float | ExprRef | dict[str, Any]
    x2: float | ExprRef | dict[str, Any]
    x2Offset: float | ExprRef | dict[str, Any]
    xOffset: float | ExprRef | dict[str, Any]
    y: float | ExprRef | dict[str, Any]
    y2: float | ExprRef | dict[str, Any]
    y2Offset: float | ExprRef | dict[str, Any]
    yOffset: float | ExprRef | dict[str, Any]


class RuleConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``RuleConfig`` mappings."""

    buildIndex: bool
    clamp: bool | Literal["x"] | Literal["y"]
    clip: bool | Literal["x"] | Literal["y"] | Literal["never"]
    color: str | ExprRef | dict[str, Any]
    cullByVisibleRange: bool | Literal["x"] | Literal["y"]
    cursor: str | ExprRef | dict[str, Any]
    fill: str | ExprRef | dict[str, Any]
    fillOpacity: float | ExprRef | dict[str, Any]
    filled: bool
    minLength: float | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    size: float | ExprRef | dict[str, Any]
    stroke: str | ExprRef | dict[str, Any]
    strokeAlign: StrokeAlign_T | ExprRef | dict[str, Any]
    strokeCap: (
        Literal["butt"]
        | Literal["square"]
        | Literal["round"]
        | ExprRef
        | dict[str, Any]
    )
    strokeDash: Sequence[float]
    strokeDashOffset: float
    strokeOpacity: float | ExprRef | dict[str, Any]
    strokeWidth: float | ExprRef | dict[str, Any]
    style: str | Sequence[str]
    tooltip: HandledTooltip | HandledTooltipKwds | None | Literal[False]
    x: float | ExprRef | dict[str, Any]
    x2: float | ExprRef | dict[str, Any]
    x2Offset: float | ExprRef | dict[str, Any]
    xOffset: float | ExprRef | dict[str, Any]
    y: float | ExprRef | dict[str, Any]
    y2: float | ExprRef | dict[str, Any]
    y2Offset: float | ExprRef | dict[str, Any]
    yOffset: float | ExprRef | dict[str, Any]


class RulerConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``RulerConfig`` mappings."""

    clear: RulerClear_T
    disabled: bool | ExprRef | dict[str, Any]
    display: RulerDisplay_T
    encodings: Sequence[PrimaryPositionalChannel_T]
    extent: RulerExtent_T
    mark: RulerMarkConfig | RulerMarkConfigKwds
    on: RulerEventType_T | RulerEventConfig | RulerEventConfigKwds | str
    snap: RulerSnap_T
    source: RulerSource_T
    touchDrag: bool | ExprRef | dict[str, Any]


class RulerEventConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``RulerEventConfig`` mappings."""

    filter: str
    type: RulerEventType_T


class RulerMarkConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``RulerMarkConfig`` mappings."""

    fill: str | ExprRef | dict[str, Any]
    fillOpacity: float | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    shadowBlur: float | ExprRef | dict[str, Any]
    shadowColor: str | ExprRef | dict[str, Any]
    shadowOffsetX: float | ExprRef | dict[str, Any]
    shadowOffsetY: float | ExprRef | dict[str, Any]
    shadowOpacity: float | ExprRef | dict[str, Any]
    stroke: str | ExprRef | dict[str, Any]
    strokeDash: Sequence[float]
    strokeWidth: float | ExprRef | dict[str, Any]
    zindex: float


class ScaleKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Scale`` mappings."""

    align: float
    assembly: str | UrlGenomeDefinition | dict[str, Any] | InlineGenomeDefinition
    base: float
    bins: Sequence[float]
    clamp: bool
    constant: float
    domain: (
        ScalarDomain_T
        | Sequence[ChromosomalLocus | dict[str, Any]]
        | SelectionDomainRef
        | dict[str, Any]
        | ViewportDomainRef
        | ExprRef
        | Sequence[float | str | bool | ExprRef | dict[str, Any]]
    )
    domainMax: float
    domainMid: float
    domainMin: float
    domainTransition: bool
    exponent: float
    gapPositions: (
        Sequence[str | float | bool]
        | Literal["chromosomes"]
        | ExprRef
        | dict[str, Any]
        | None
    )
    gapWidth: float | ExprRef | dict[str, Any] | None
    interpolate: (
        ScaleInterpolate_T | ScaleInterpolateParams | ScaleInterpolateParamsKwds
    )
    name: str
    nice: bool | float | dict[str, Any]
    numberingOffset: float
    padding: float | ExprRef | dict[str, Any]
    paddingInner: float | ExprRef | dict[str, Any]
    paddingOuter: float | ExprRef | dict[str, Any]
    range: (
        Sequence[float | str | ExprRef | dict[str, Any]]
        | str
        | ExprRef
        | dict[str, Any]
    )
    reverse: bool
    round: bool
    scheme: str | SchemeParams | SchemeParamsKwds | ExprRef | dict[str, Any]
    type: ScaleType_T
    viewport: Sequence[float] | None
    zero: bool
    zoom: bool | ZoomParams | ZoomParamsKwds


class ScaleConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``ScaleConfig`` mappings."""

    align: float
    assembly: str | UrlGenomeDefinition | dict[str, Any] | InlineGenomeDefinition
    base: float
    bins: Sequence[float]
    clamp: bool
    constant: float
    domain: (
        ScalarDomain_T
        | Sequence[ChromosomalLocus | dict[str, Any]]
        | SelectionDomainRef
        | dict[str, Any]
        | ViewportDomainRef
        | ExprRef
        | Sequence[float | str | bool | ExprRef | dict[str, Any]]
    )
    domainMax: float
    domainMid: float
    domainMin: float
    domainTransition: bool
    exponent: float
    gapPositions: (
        Sequence[str | float | bool]
        | Literal["chromosomes"]
        | ExprRef
        | dict[str, Any]
        | None
    )
    gapWidth: float | ExprRef | dict[str, Any] | None
    index: dict[str, Any]
    interpolate: (
        ScaleInterpolate_T | ScaleInterpolateParams | ScaleInterpolateParamsKwds
    )
    locus: dict[str, Any]
    name: str
    nice: bool | float | dict[str, Any]
    nominal: dict[str, Any]
    nominalColorScheme: str | SchemeParams | SchemeParamsKwds
    numberingOffset: float
    ordinal: dict[str, Any]
    ordinalColorScheme: str | SchemeParams | SchemeParamsKwds
    padding: float | ExprRef | dict[str, Any]
    paddingInner: float | ExprRef | dict[str, Any]
    paddingOuter: float | ExprRef | dict[str, Any]
    quantitative: dict[str, Any]
    quantitativeColorScheme: str | SchemeParams | SchemeParamsKwds
    range: (
        Sequence[float | str | ExprRef | dict[str, Any]]
        | str
        | ExprRef
        | dict[str, Any]
    )
    reverse: bool
    round: bool
    scheme: str | SchemeParams | SchemeParamsKwds | ExprRef | dict[str, Any]
    type: ScaleType_T
    viewport: Sequence[float] | None
    zero: bool
    zoom: bool | ZoomParams | ZoomParamsKwds


class ScaleInterpolateParamsKwds(TypedDict, total=False):
    """TypedDict helper for raw ``ScaleInterpolateParams`` mappings."""

    gamma: float
    type: Literal["rgb", "cubehelix", "cubehelix-long"]


class SchemeParamsKwds(TypedDict, total=False):
    """TypedDict helper for raw ``SchemeParams`` mappings."""

    count: float
    extent: Sequence[float]
    name: str | ExprRef | dict[str, Any]


class SeparatorPropsKwds(TypedDict, total=False):
    """TypedDict helper for raw ``SeparatorProps`` mappings."""

    buildIndex: bool
    clamp: bool | Literal["x"] | Literal["y"]
    clip: bool | Literal["x"] | Literal["y"] | Literal["never"]
    color: str | ExprRef | dict[str, Any]
    cullByVisibleRange: bool | Literal["x"] | Literal["y"]
    cursor: str | ExprRef | dict[str, Any]
    fill: str | ExprRef | dict[str, Any]
    fillOpacity: float | ExprRef | dict[str, Any]
    filled: bool
    includePlotMargin: bool
    minLength: float | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    size: float | ExprRef | dict[str, Any]
    stroke: str | ExprRef | dict[str, Any]
    strokeAlign: StrokeAlign_T | ExprRef | dict[str, Any]
    strokeCap: (
        Literal["butt"]
        | Literal["square"]
        | Literal["round"]
        | ExprRef
        | dict[str, Any]
    )
    strokeDash: Sequence[float]
    strokeDashOffset: float
    strokeOpacity: float | ExprRef | dict[str, Any]
    strokeWidth: float | ExprRef | dict[str, Any]
    style: str | Sequence[str]
    tooltip: HandledTooltip | HandledTooltipKwds | None | Literal[False]
    type: Literal["rule"]
    x: float | ExprRef | dict[str, Any]
    x2: float | ExprRef | dict[str, Any]
    x2Offset: float | ExprRef | dict[str, Any]
    xOffset: float | ExprRef | dict[str, Any]
    y: float | ExprRef | dict[str, Any]
    y2: float | ExprRef | dict[str, Any]
    y2Offset: float | ExprRef | dict[str, Any]
    yOffset: float | ExprRef | dict[str, Any]
    zindex: float


class SizeDefKwds(TypedDict, total=False):
    """TypedDict helper for raw ``SizeDef`` mappings."""

    grow: float
    maxPx: float
    minPx: float
    px: float


class StepKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Step`` mappings."""

    step: float | ExprRef | dict[str, Any]


class TextConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``TextConfig`` mappings."""

    align: Align_T
    angle: float | ExprRef | dict[str, Any]
    baseline: Baseline_T
    buildIndex: bool
    clamp: bool | Literal["x"] | Literal["y"]
    clip: bool | Literal["x"] | Literal["y"] | Literal["never"]
    color: str | ExprRef | dict[str, Any]
    cullByVisibleRange: bool | Literal["x"] | Literal["y"]
    cursor: str | ExprRef | dict[str, Any]
    dx: float
    dy: float
    fill: str | ExprRef | dict[str, Any]
    fillOpacity: float | ExprRef | dict[str, Any]
    fitToBand: bool | ExprRef | dict[str, Any]
    flushX: bool | ExprRef | dict[str, Any]
    flushY: bool | ExprRef | dict[str, Any]
    font: str
    fontStyle: FontStyle_T
    fontWeight: FontWeight_T
    logoLetters: bool | ExprRef | dict[str, Any]
    opacity: float | ExprRef | dict[str, Any]
    paddingX: float | ExprRef | dict[str, Any]
    paddingY: float | ExprRef | dict[str, Any]
    size: float | ExprRef | dict[str, Any]
    squeeze: bool | ExprRef | dict[str, Any]
    style: str | Sequence[str]
    text: Scalar_T | ExprRef | dict[str, Any]
    tooltip: HandledTooltip | HandledTooltipKwds | None | Literal[False]
    viewportEdgeFadeDistanceBottom: float | ExprRef | dict[str, Any]
    viewportEdgeFadeDistanceLeft: float | ExprRef | dict[str, Any]
    viewportEdgeFadeDistanceRight: float | ExprRef | dict[str, Any]
    viewportEdgeFadeDistanceTop: float | ExprRef | dict[str, Any]
    viewportEdgeFadeWidthBottom: float | ExprRef | dict[str, Any]
    viewportEdgeFadeWidthLeft: float | ExprRef | dict[str, Any]
    viewportEdgeFadeWidthRight: float | ExprRef | dict[str, Any]
    viewportEdgeFadeWidthTop: float | ExprRef | dict[str, Any]
    x: float | ExprRef | dict[str, Any]
    x2: float | ExprRef | dict[str, Any]
    x2Offset: float | ExprRef | dict[str, Any]
    xOffset: float | ExprRef | dict[str, Any]
    y: float | ExprRef | dict[str, Any]
    y2: float | ExprRef | dict[str, Any]
    y2Offset: float | ExprRef | dict[str, Any]
    yOffset: float | ExprRef | dict[str, Any]


class TitleKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Title`` mappings."""

    align: Align_T
    anchor: TitleAnchor_T
    angle: float | ExprRef | dict[str, Any]
    baseline: Baseline_T
    color: str | ExprRef | dict[str, Any]
    dx: float
    dy: float
    font: str
    fontSize: float | ExprRef | dict[str, Any]
    fontStyle: FontStyle_T
    fontWeight: FontWeight_T
    frame: TitleFrame_T
    offset: float
    orient: TitleOrient_T
    reserve: bool
    style: str | Sequence[str]
    subtitle: str | ExprRef | dict[str, Any]
    subtitleColor: str | ExprRef | dict[str, Any]
    subtitleFont: str
    subtitleFontSize: float | ExprRef | dict[str, Any]
    subtitleFontStyle: FontStyle_T
    subtitleFontWeight: FontWeight_T
    subtitlePadding: float
    text: str | ExprRef | dict[str, Any]
    zindex: float


class TitleConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``TitleConfig`` mappings."""

    align: Align_T
    anchor: TitleAnchor_T
    angle: float | ExprRef | dict[str, Any]
    baseline: Baseline_T
    color: str | ExprRef | dict[str, Any]
    dx: float
    dy: float
    font: str
    fontSize: float | ExprRef | dict[str, Any]
    fontStyle: FontStyle_T
    fontWeight: FontWeight_T
    frame: TitleFrame_T
    offset: float
    orient: TitleOrient_T
    reserve: bool
    style: str | Sequence[str]
    subtitle: str | ExprRef | dict[str, Any]
    subtitleColor: str | ExprRef | dict[str, Any]
    subtitleFont: str
    subtitleFontSize: float | ExprRef | dict[str, Any]
    subtitleFontStyle: FontStyle_T
    subtitleFontWeight: FontWeight_T
    subtitlePadding: float
    zindex: float


class ViewBackgroundKwds(TypedDict, total=False):
    """TypedDict helper for raw ``ViewBackground`` mappings."""

    fill: str | ExprRef | dict[str, Any]
    fillOpacity: float
    shadowBlur: float | ExprRef | dict[str, Any]
    shadowColor: str | ExprRef | dict[str, Any]
    shadowOffsetX: float | ExprRef | dict[str, Any]
    shadowOffsetY: float | ExprRef | dict[str, Any]
    shadowOpacity: float | ExprRef | dict[str, Any]
    stroke: str | ExprRef | dict[str, Any]
    strokeOpacity: float
    strokeWidth: float
    strokeZindex: float
    style: str | Sequence[str]
    zindex: float


class ViewConfigKwds(TypedDict, total=False):
    """TypedDict helper for raw ``ViewConfig`` mappings."""

    continuousHeight: float
    continuousWidth: float
    discreteHeight: float | Step | StepKwds
    discreteWidth: float | Step | StepKwds
    fill: str | ExprRef | dict[str, Any]
    fillOpacity: float
    shadowBlur: float | ExprRef | dict[str, Any]
    shadowColor: str | ExprRef | dict[str, Any]
    shadowOffsetX: float | ExprRef | dict[str, Any]
    shadowOffsetY: float | ExprRef | dict[str, Any]
    shadowOpacity: float | ExprRef | dict[str, Any]
    step: float | ExprRef | dict[str, Any]
    stroke: str | ExprRef | dict[str, Any]
    strokeOpacity: float
    strokeWidth: float
    strokeZindex: float
    zindex: float


class ZoomParamsKwds(TypedDict, total=False):
    """TypedDict helper for raw ``ZoomParams`` mappings."""

    extent: (
        ScalarDomain_T
        | Sequence[ChromosomalLocus | dict[str, Any]]
        | Literal["data"]
        | Literal["unbounded"]
    )


class AxesKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Axes`` mappings."""

    x: GenomeAxis | GenomeAxisKwds
    y: GenomeAxis | GenomeAxisKwds


class LegendsKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Legends`` mappings."""

    angle: Legend | LegendKwds
    color: Legend | LegendKwds
    dx: Legend | LegendKwds
    dy: Legend | LegendKwds
    fill: Legend | LegendKwds
    fillOpacity: Legend | LegendKwds
    opacity: Legend | LegendKwds
    shape: Legend | LegendKwds
    size: Legend | LegendKwds
    stroke: Legend | LegendKwds
    strokeOpacity: Legend | LegendKwds
    strokeWidth: Legend | LegendKwds
    x2Offset: Legend | LegendKwds
    xOffset: Legend | LegendKwds
    y2Offset: Legend | LegendKwds
    yOffset: Legend | LegendKwds


class AxisResolveKwds(TypedDict, total=False):
    """TypedDict helper for raw ``AxisResolve`` mappings."""

    pass


class LegendResolveKwds(TypedDict, total=False):
    """TypedDict helper for raw ``LegendResolve`` mappings."""

    pass


class ScaleResolveKwds(TypedDict, total=False):
    """TypedDict helper for raw ``ScaleResolve`` mappings."""

    pass


class ResolveKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Resolve`` mappings."""

    axis: AxisResolveKwds
    legend: LegendResolveKwds
    scale: ScaleResolveKwds


class ScalesKwds(TypedDict, total=False):
    """TypedDict helper for raw ``Scales`` mappings."""

    angle: Scale | ScaleKwds
    color: Scale | ScaleKwds
    direction: Scale | ScaleKwds
    dx: Scale | ScaleKwds
    dy: Scale | ScaleKwds
    fill: Scale | ScaleKwds
    fillOpacity: Scale | ScaleKwds
    opacity: Scale | ScaleKwds
    shape: Scale | ScaleKwds
    size: Scale | ScaleKwds
    stroke: Scale | ScaleKwds
    strokeOpacity: Scale | ScaleKwds
    strokeWidth: Scale | ScaleKwds
    x: Scale | ScaleKwds
    x2: Scale | ScaleKwds
    x2Offset: Scale | ScaleKwds
    xOffset: Scale | ScaleKwds
    y: Scale | ScaleKwds
    y2: Scale | ScaleKwds
    y2Offset: Scale | ScaleKwds
    yOffset: Scale | ScaleKwds


__all__ = [
    "AxisKwds",
    "AxisConfigKwds",
    "BindCheckboxKwds",
    "BindInputKwds",
    "BindRadioSelectKwds",
    "BindRangeKwds",
    "CompareParamsKwds",
    "DataFormatKwds",
    "DynamicOpacityKwds",
    "EncodingKwds",
    "EventConfigKwds",
    "GenomeAxisKwds",
    "GenomeSpyConfigKwds",
    "HandledTooltipKwds",
    "LegendKwds",
    "LegendConfigKwds",
    "LinkConfigKwds",
    "MarkConfigKwds",
    "PaddingsKwds",
    "ParameterKwds",
    "ParseKwds",
    "PointConfigKwds",
    "RangeConfigKwds",
    "RectConfigKwds",
    "RuleConfigKwds",
    "RulerConfigKwds",
    "RulerEventConfigKwds",
    "RulerMarkConfigKwds",
    "ScaleKwds",
    "ScaleConfigKwds",
    "ScaleInterpolateParamsKwds",
    "SchemeParamsKwds",
    "SeparatorPropsKwds",
    "SizeDefKwds",
    "StepKwds",
    "TextConfigKwds",
    "TitleKwds",
    "TitleConfigKwds",
    "ViewBackgroundKwds",
    "ViewConfigKwds",
    "ZoomParamsKwds",
    "AxesKwds",
    "LegendsKwds",
    "AxisResolveKwds",
    "LegendResolveKwds",
    "ScaleResolveKwds",
    "ResolveKwds",
    "ScalesKwds",
]
