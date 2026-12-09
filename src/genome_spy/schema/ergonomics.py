"""Generated from the GenomeSpy JSON Schema. Do not edit by hand."""

from __future__ import annotations
from collections.abc import Sequence
from typing import Any, Self, Literal, overload

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from genome_spy.channels import DatumChannel, LocusChannel, ValueChannel
    from genome_spy._parameters import Parameter
    from genome_spy._expressions import ExpressionOperand

from genome_spy._expressions import DatumExpression
from genome_spy.schema._typing import (
    Align_T,
    AxisOrient_T,
    AxisPlacement_T,
    Baseline_T,
    ChannelWithScale_T,
    DomEventType_T,
    FieldName_T,
    Field_T,
    FontStyle_T,
    FontWeight_T,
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
    SelectionExtent_T,
    SortOrder_T,
    TitleAnchor_T,
    TitleFrame_T,
    TitleOrient_T,
    Type_T,
)
from genome_spy.schema._kwds import (
    AxisConfigKwds,
    BindCheckboxKwds,
    BindInputKwds,
    BindRadioSelectKwds,
    BindRangeKwds,
    EventConfigKwds,
    GenomeAxisKwds,
    LegendConfigKwds,
    LinkConfigKwds,
    MarkConfigKwds,
    ParseKwds,
    PointConfigKwds,
    RangeConfigKwds,
    RectConfigKwds,
    RuleConfigKwds,
    RulerConfigKwds,
    RulerEventConfigKwds,
    RulerMarkConfigKwds,
    ScaleConfigKwds,
    ScaleInterpolateParamsKwds,
    ScaleKwds,
    SchemeParamsKwds,
    StepKwds,
    TextConfigKwds,
    TitleConfigKwds,
    ViewConfigKwds,
    ZoomParamsKwds,
)
from genome_spy.schemapi import Undefined, UndefinedType
from genome_spy.schema import core


class DatumChannelMethodMixin:
    """Schema-derived methods for ``datum`` channels."""

    def axis(
        self,
        value: core.GenomeAxis | GenomeAxisKwds | None | object = Undefined,
        /,
        *,
        chromGrid: bool | UndefinedType = Undefined,
        chromGridCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        chromGridColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        chromGridDash: Sequence[float] | UndefinedType = Undefined,
        chromGridDashOffset: float | UndefinedType = Undefined,
        chromGridFillEven: str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        chromGridFillOdd: str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        chromGridOpacity: float | UndefinedType = Undefined,
        chromGridWidth: float | UndefinedType = Undefined,
        chromLabelAlign: Align_T | UndefinedType = Undefined,
        chromLabelColor: str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        chromLabelFont: str | UndefinedType = Undefined,
        chromLabelFontSize: float | UndefinedType = Undefined,
        chromLabelFontStyle: FontStyle_T | UndefinedType = Undefined,
        chromLabelFontWeight: FontWeight_T | UndefinedType = Undefined,
        chromLabelPadding: float | UndefinedType = Undefined,
        chromLabels: bool | UndefinedType = Undefined,
        chromTickColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        chromTickDash: Sequence[float] | UndefinedType = Undefined,
        chromTickDashOffset: float | UndefinedType = Undefined,
        chromTickSize: float | UndefinedType = Undefined,
        chromTickWidth: float | UndefinedType = Undefined,
        chromTicks: bool | UndefinedType = Undefined,
        domain: bool | UndefinedType = Undefined,
        domainCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        domainColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        domainDash: Sequence[float] | UndefinedType = Undefined,
        domainDashOffset: float | UndefinedType = Undefined,
        domainWidth: float | UndefinedType = Undefined,
        extraValues: Sequence[float] | UndefinedType = Undefined,
        format: str | UndefinedType = Undefined,
        grid: bool | UndefinedType = Undefined,
        gridCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        gridColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        gridDash: Sequence[float] | UndefinedType = Undefined,
        gridDashOffset: float | UndefinedType = Undefined,
        gridOpacity: float | UndefinedType = Undefined,
        gridWidth: float | UndefinedType = Undefined,
        labelAlign: Align_T | UndefinedType = Undefined,
        labelAngle: float | UndefinedType = Undefined,
        labelBaseline: Baseline_T | UndefinedType = Undefined,
        labelColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        labelFlush: bool | float | UndefinedType = Undefined,
        labelFlushOffset: float | UndefinedType = Undefined,
        labelFont: str | UndefinedType = Undefined,
        labelFontSize: float | UndefinedType = Undefined,
        labelFontStyle: FontStyle_T | UndefinedType = Undefined,
        labelFontWeight: FontWeight_T | UndefinedType = Undefined,
        labelLimit: float | UndefinedType = Undefined,
        labelOverlap: bool
        | Literal["parity"]
        | Literal["greedy"]
        | UndefinedType = Undefined,
        labelPadding: float | UndefinedType = Undefined,
        labelSeparation: float | UndefinedType = Undefined,
        labelSqueeze: bool | UndefinedType = Undefined,
        labels: bool | UndefinedType = Undefined,
        maxExtent: float | UndefinedType = Undefined,
        minExtent: float | UndefinedType = Undefined,
        offset: float | UndefinedType = Undefined,
        orient: AxisOrient_T | UndefinedType = Undefined,
        placement: AxisPlacement_T | UndefinedType = Undefined,
        style: str | Sequence[str] | None | UndefinedType = Undefined,
        tickCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        tickColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        tickCount: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        tickDash: Sequence[float] | UndefinedType = Undefined,
        tickDashOffset: float | UndefinedType = Undefined,
        tickEndpoints: bool | Literal["only"] | UndefinedType = Undefined,
        tickMinStep: float | UndefinedType = Undefined,
        tickSize: float | UndefinedType = Undefined,
        tickWidth: float | UndefinedType = Undefined,
        ticks: bool | UndefinedType = Undefined,
        title: str | None | UndefinedType = Undefined,
        titleColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        titleFit: Literal["point", "range"] | UndefinedType = Undefined,
        titleFont: str | UndefinedType = Undefined,
        titleFontSize: float | UndefinedType = Undefined,
        titleFontStyle: FontStyle_T | UndefinedType = Undefined,
        titleFontWeight: FontWeight_T | UndefinedType = Undefined,
        titleOpacity: float | UndefinedType = Undefined,
        titlePadding: float | UndefinedType = Undefined,
        values: Sequence[Any] | UndefinedType = Undefined,
        zindex: float | UndefinedType = Undefined,
    ) -> Self:
        """Return a channel with a axis configuration.

        Args:
            chromGrid (bool): A boolean flag indicating if chromosome grid lines should be included as part of the axis. __Default value:__ ``false``
            chromGridCap (Literal['butt', 'round', 'square']): The stroke cap for the chromosome grid line's ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            chromGridColor (str | ExprRef | dict[str, Any]): Color of grid lines. __Default value:__ ``lightgray``
            chromGridDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed chromosome grid mark lines.
            chromGridDashOffset (float): The pixel offset at which to start drawing with the chromosome grid mark dash array.
            chromGridFillEven (str | ExprRef | dict[str, Any]): Fill color of odd chromosomes. __Default value:__ (none)
            chromGridFillOdd (str | ExprRef | dict[str, Any]): Fill color of odd chromosomes. __Default value:__ (none)
            chromGridOpacity (float): The opacity of the chromosome grid lines. __Default value:__ ``1``
            chromGridWidth (float): Width of the chromosome grid lines. __Default value:__ ``1``
            chromLabelAlign (Align_T): Horizontal text alignment of chromosome name labels. __Default value:__ ``"left"``
            chromLabelColor (str | ExprRef | dict[str, Any]): Text color of chromosome name labels. __Default value:__ ``"black"``
            chromLabelFont (str): The font of chromosome name labels.
            chromLabelFontSize (float): Font size of chromosome name labels, in pixels. __Default value:__ ``13``
            chromLabelFontStyle (FontStyle_T): Font style of chromosome name labels. __Default value:__ ``"normal"``
            chromLabelFontWeight (FontWeight_T): Font weight of chromosome name labels. __Default value:__ ``"normal"``
            chromLabelPadding (float): The padding, in pixels, between chromosome boundary ticks and chromosome name labels. __Default value:__ ``7``
            chromLabels (bool): A boolean flag indicating if chromosome name labels should be included as part of the genome axis. __Default value:__ ``true``
            chromTickColor (str | ExprRef | dict[str, Any]): The color of chromosome boundary ticks. __Default value:__ ``"#989898"``
            chromTickDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed chromosome boundary ticks. __Default value:__ ``[4, 2]``
            chromTickDashOffset (float): The pixel offset at which to start drawing with the chromosome tick dash array. __Default value:__ ``1``
            chromTickSize (float): The size in pixels of chromosome boundary ticks. __Default value:__ ``18``
            chromTickWidth (float): The width, in pixels, of chromosome boundary ticks. __Default value:__ ``1``
            chromTicks (bool): A boolean flag indicating if chromosome boundary ticks should be included as part of the genome axis. __Default value:__ ``true``
            domain (bool): A boolean flag indicating if the domain (the axis baseline) should be included as part of the axis. __Default value:__ ``true``
            domainCap (Literal['butt', 'round', 'square']): The stroke cap for the domain line's ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            domainColor (str | ExprRef | dict[str, Any]): Color of axis domain line. __Default value:__ ``"gray"``.
            domainDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed domain lines.
            domainDashOffset (float): The pixel offset at which to start drawing with the domain dash array.
            domainWidth (float): Stroke width of axis domain line __Default value:__ ``1``
            extraValues (Sequence[float]): Additional tick and label values to include alongside automatically generated ticks on continuous scales. Values outside the visible scale range are omitted and duplicates are removed. During automatic overlap removal, these labels are reduced against other explicitly specified labels but take precedence over automatically generated labels. This property is ignored on discrete scales and when ``values`` is set.
            format (str): The format specifier pattern for axis labels. Must be a legal d3-format specifier.
            grid (bool): A boolean flag indicating if grid lines should be included as part of the axis. __Default value:__ ``false``
            gridCap (Literal['butt', 'round', 'square']): The stroke cap for the grid line's ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            gridColor (str | ExprRef | dict[str, Any]): Color of grid lines. __Default value:__ ``lightgray``
            gridDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed grid mark lines.
            gridDashOffset (float): The pixel offset at which to start drawing with the grid mark dash array.
            gridOpacity (float): The opacity of the grid lines. __Default value:__ ``1``
            gridWidth (float): Width of the grid lines. __Default value:__ ``1``
            labelAlign (Align_T): Horizontal text alignment of axis tick labels, overriding the default setting for the current axis orientation.
            labelAngle (float): The rotation angle of the axis labels. __Default value:__ ``-90`` for nominal and ordinal fields; ``0`` otherwise.
            labelBaseline (Baseline_T): Vertical text baseline of axis tick labels, overriding the default setting for the current axis orientation. One of ``"alphabetic"`` (default), ``"top"``, ``"middle"``, ``"bottom"``.
            labelColor (str | ExprRef | dict[str, Any]): The color of the tick label, can be in hex color code or regular color name.
            labelFlush (bool | float): Indicates whether labels near the beginning or end of the axis should be aligned flush with the scale range. A number specifies the endpoint distance threshold in pixels. ``true`` uses a threshold of one pixel. Flushing is supported for quantitative, index, and locus axes. By default, it is enabled for non-zoomable x axes of these types. On a zoomable x axis with a configured bounded zoom extent, ticks matching the extent boundaries are flushed while they remain visible. Other zoomable ticks and y-axis ticks are not flushed by default. Flushing supports label angles that are multiples of 90 degrees. The automatic behavior is disabled at other angles.
            labelFlushOffset (float): The number of pixels by which to move flush-adjusted labels outward from the axis range. __Default value:__ ``0``
            labelFont (str): The font of the tick label.
            labelFontSize (float): The font size of the label, in pixels.
            labelFontStyle (FontStyle_T): Font style of the title.
            labelFontWeight (FontWeight_T): Font weight of axis tick labels.
            labelLimit (float): Maximum text width of axis tick labels in pixels. Labels that exceed this width are shortened with an ellipsis before layout. Set ``0`` to disable truncation. __Default value:__ ``180``
            labelOverlap (bool | Literal['parity'] | Literal['greedy']): The strategy for removing overlapping axis labels. ``true`` uses the ``"parity"`` strategy. ``"parity"`` removes every other label until the remaining labels no longer overlap. ``"greedy"`` keeps each label that does not overlap the previously retained label. ``false`` disables overlap removal. By default, overlap removal uses ``"parity"`` for linear-like continuous scales and ``"greedy"`` for logarithmic and symlog scales. It is disabled for discrete scales. Overlap removal supports label angles that are multiples of 90 degrees. The automatic behavior is disabled at other angles.
            labelPadding (float): The padding, in pixels, between axis and text labels. __Default value:__ ``2``
            labelSeparation (float): The minimum separation, in pixels, between retained axis labels. __Default value:__ ``2``
            labelSqueeze (bool): Shrink each tick label uniformly to fit its band, accounting for label rotation. Supported only for band scales. Enables ranged text fitting and bypasses ``labelOverlap``, including an explicitly configured strategy. Labels stay aligned with their bands at viewport edges. Very small labels fade out using the text mark's normal fitting behavior. __Default value:__ ``false``
            labels (bool): A boolean flag indicating if labels should be included as part of the axis. __Default value:__ ``true``.
            maxExtent (float): The maximum extent in pixels that axis ticks and labels should use. This determines a maximum offset value for axis titles. __Default value:__ ``undefined``.
            minExtent (float): The minimum extent in pixels that axis ticks and labels should use. This determines a minimum offset value for axis titles. __Default value:__ ``30`` for y-axis; ``undefined`` for x-axis.
            offset (float): The orthogonal offset in pixels by which to displace the axis from its position along the edge of the chart.
            orient (AxisOrient_T): The orientation of the axis. One of ``"top"``, ``"bottom"``, ``"left"`` or ``"right"``. The orientation can be used to further specialize the axis type (e.g., a y axis oriented for the right edge of the chart). __Default value:__ ``"bottom"`` for x-axes and ``"left"`` for y-axes.
            placement (AxisPlacement_T): Placement of the axis relative to the plotting area. Outside axes reserve layout space outside the plot. Inside axes are mirrored into the plot and do not reserve external layout space. __Default value:__ ``"outside"``.
            style (str | Sequence[str] | None): Named style reference(s) resolved from ``config.style``. If an array is provided, later styles override earlier ones. Set to ``null`` to reset inherited axis styles.
            tickCap (Literal['butt', 'round', 'square']): The stroke cap for the tick lines' ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            tickColor (str | ExprRef | dict[str, Any]): The color of the axis's tick. __Default value:__ ``"gray"``
            tickCount (float | ExprRef | dict[str, Any]): A desired number of ticks, for axes visualizing quantitative scales. The resulting number may be different so that values are "nice" (multiples of ``2``, ``5``, ``10``) and lie within the underlying scale's range. An expression reference can use ``axisLength`` for the current length of the axis in pixels. For example, ``{ "expr": "ceil(axisLength / 40)" }`` requests one tick per 40 pixels. __Default value:__ an expression based on ``axisLength``
            tickDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed tick mark lines.
            tickDashOffset (float): The pixel offset at which to start drawing with the tick mark dash array.
            tickEndpoints (bool | Literal['only']): Add ticks at both ends of the current continuous scale domain without changing the domain. Set to ``"only"`` to show only the endpoints, omitting generated ticks and ``extraValues``. They update with the scale and take the same label priority as ``extraValues``. Use ``labelFlush: true`` to align their labels inward along the axis. Ignored on discrete scales and when ``values`` is set. __Default value:__ ``false``
            tickMinStep (float): The minimum desired step between axis ticks, in terms of scale domain values. For example, a value of ``1`` indicates that ticks should not be less than 1 unit apart. If ``tickMinStep`` is specified, the ``tickCount`` value will be adjusted, if necessary, to enforce the minimum step value.
            tickSize (float): The size in pixels of axis ticks. __Default value:__ ``5``
            tickWidth (float): The width, in pixels, of ticks. __Default value:__ ``1``
            ticks (bool): Boolean value that determines whether the axis should include ticks. __Default value:__ ``true``
            title (str | None): A title for the axis. By default, the title is derived from the encoding title, field, or expression. Set to ``null`` to remove it.
            titleColor (str | ExprRef | dict[str, Any]): Color of the title, can be in hex color code or regular color name.
            titleFit (Literal['point', 'range']): Fitting mode for the axis title. ``"point"`` anchors the title at the center of the axis without constraining its length. ``"range"`` constrains the title to the axis span using ranged text, allowing it to be squeezed to fit and kept visible inside scrollable viewports. __Default value:__ ``"point"``
            titleFont (str): Font of the title. (e.g., ``"Helvetica Neue"``).
            titleFontSize (float): Font size of the title.
            titleFontStyle (FontStyle_T): Font style of the title.
            titleFontWeight (FontWeight_T): Font weight of the title. This can be either a string (e.g ``"bold"``, ``"normal"``) or a number (``100``, ``200``, ``300``, ..., ``900`` where ``"normal"`` = ``400`` and ``"bold"`` = ``700``).
            titleOpacity (float): Opacity of the axis title.
            titlePadding (float): The padding, in pixels, between title and axis.
            values (Sequence[Any]): Explicitly set the visible axis tick and label values. During automatic overlap removal, these labels are reduced against each other but take precedence over automatically generated labels.
            zindex (float): Z-order of the axis relative to the view content. Values greater than ``0`` render after the view marks. Values less than or equal to ``0`` render before the marks. __Default value:__ ``0``, or ``10`` when the view content is clipped or scrollable.
        """
        defined = {
            "chromGrid": chromGrid,
            "chromGridCap": chromGridCap,
            "chromGridColor": chromGridColor,
            "chromGridDash": chromGridDash,
            "chromGridDashOffset": chromGridDashOffset,
            "chromGridFillEven": chromGridFillEven,
            "chromGridFillOdd": chromGridFillOdd,
            "chromGridOpacity": chromGridOpacity,
            "chromGridWidth": chromGridWidth,
            "chromLabelAlign": chromLabelAlign,
            "chromLabelColor": chromLabelColor,
            "chromLabelFont": chromLabelFont,
            "chromLabelFontSize": chromLabelFontSize,
            "chromLabelFontStyle": chromLabelFontStyle,
            "chromLabelFontWeight": chromLabelFontWeight,
            "chromLabelPadding": chromLabelPadding,
            "chromLabels": chromLabels,
            "chromTickColor": chromTickColor,
            "chromTickDash": chromTickDash,
            "chromTickDashOffset": chromTickDashOffset,
            "chromTickSize": chromTickSize,
            "chromTickWidth": chromTickWidth,
            "chromTicks": chromTicks,
            "domain": domain,
            "domainCap": domainCap,
            "domainColor": domainColor,
            "domainDash": domainDash,
            "domainDashOffset": domainDashOffset,
            "domainWidth": domainWidth,
            "extraValues": extraValues,
            "format": format,
            "grid": grid,
            "gridCap": gridCap,
            "gridColor": gridColor,
            "gridDash": gridDash,
            "gridDashOffset": gridDashOffset,
            "gridOpacity": gridOpacity,
            "gridWidth": gridWidth,
            "labelAlign": labelAlign,
            "labelAngle": labelAngle,
            "labelBaseline": labelBaseline,
            "labelColor": labelColor,
            "labelFlush": labelFlush,
            "labelFlushOffset": labelFlushOffset,
            "labelFont": labelFont,
            "labelFontSize": labelFontSize,
            "labelFontStyle": labelFontStyle,
            "labelFontWeight": labelFontWeight,
            "labelLimit": labelLimit,
            "labelOverlap": labelOverlap,
            "labelPadding": labelPadding,
            "labelSeparation": labelSeparation,
            "labelSqueeze": labelSqueeze,
            "labels": labels,
            "maxExtent": maxExtent,
            "minExtent": minExtent,
            "offset": offset,
            "orient": orient,
            "placement": placement,
            "style": style,
            "tickCap": tickCap,
            "tickColor": tickColor,
            "tickCount": tickCount,
            "tickDash": tickDash,
            "tickDashOffset": tickDashOffset,
            "tickEndpoints": tickEndpoints,
            "tickMinStep": tickMinStep,
            "tickSize": tickSize,
            "tickWidth": tickWidth,
            "ticks": ticks,
            "title": title,
            "titleColor": titleColor,
            "titleFit": titleFit,
            "titleFont": titleFont,
            "titleFontSize": titleFontSize,
            "titleFontStyle": titleFontStyle,
            "titleFontWeight": titleFontWeight,
            "titleOpacity": titleOpacity,
            "titlePadding": titlePadding,
            "values": values,
            "zindex": zindex,
        }
        defined = {key: item for key, item in defined.items() if item is not Undefined}
        return self._with_nested("axis", value, **defined)  # type: ignore[attr-defined, no-any-return]

    def band(
        self,
        value: float,
    ) -> Self:
        """Return a channel with ``band`` updated."""
        return self._with_property("band", value)  # type: ignore[attr-defined, no-any-return]

    def buildIndex(
        self,
        value: bool,
    ) -> Self:
        """Return a channel with ``buildIndex`` updated."""
        return self._with_property("buildIndex", value)  # type: ignore[attr-defined, no-any-return]

    def condition(
        self,
        value: Any,
    ) -> Self:
        """Return a channel with ``condition`` updated."""
        return self._with_property("condition", value)  # type: ignore[attr-defined, no-any-return]

    def description(
        self,
        value: str,
    ) -> Self:
        """Return a channel with ``description`` updated."""
        return self._with_property("description", value)  # type: ignore[attr-defined, no-any-return]

    def domainInert(
        self,
        value: bool,
    ) -> Self:
        """Return a channel with ``domainInert`` updated."""
        return self._with_property("domainInert", value)  # type: ignore[attr-defined, no-any-return]

    def format(
        self,
        value: str,
    ) -> Self:
        """Return a channel with ``format`` updated."""
        return self._with_property("format", value)  # type: ignore[attr-defined, no-any-return]

    def resolutionChannel(
        self,
        value: ChannelWithScale_T,
    ) -> Self:
        """Return a channel with ``resolutionChannel`` updated."""
        return self._with_property("resolutionChannel", value)  # type: ignore[attr-defined, no-any-return]

    def scale(
        self,
        value: core.Scale | ScaleKwds | None | object = Undefined,
        /,
        *,
        align: float | UndefinedType = Undefined,
        assembly: str
        | core.UrlGenomeDefinition
        | dict[str, Any]
        | core.InlineGenomeDefinition
        | UndefinedType = Undefined,
        base: float | UndefinedType = Undefined,
        bins: Sequence[float] | UndefinedType = Undefined,
        clamp: bool | UndefinedType = Undefined,
        constant: float | UndefinedType = Undefined,
        domain: ScalarDomain_T
        | Sequence[core.ChromosomalLocus | dict[str, Any]]
        | core.SelectionDomainRef
        | dict[str, Any]
        | core.ViewportDomainRef
        | core.ExprRef
        | Sequence[float | str | bool | core.ExprRef | dict[str, Any]]
        | UndefinedType = Undefined,
        domainMax: float | UndefinedType = Undefined,
        domainMid: float | UndefinedType = Undefined,
        domainMin: float | UndefinedType = Undefined,
        domainTransition: bool | UndefinedType = Undefined,
        exponent: float | UndefinedType = Undefined,
        gapPositions: Sequence[str | float | bool]
        | Literal["chromosomes"]
        | core.ExprRef
        | dict[str, Any]
        | None
        | UndefinedType = Undefined,
        gapWidth: float
        | core.ExprRef
        | dict[str, Any]
        | None
        | UndefinedType = Undefined,
        interpolate: ScaleInterpolate_T
        | core.ScaleInterpolateParams
        | ScaleInterpolateParamsKwds
        | UndefinedType = Undefined,
        name: str | UndefinedType = Undefined,
        nice: bool | float | dict[str, Any] | UndefinedType = Undefined,
        numberingOffset: float | UndefinedType = Undefined,
        padding: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        paddingInner: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        paddingOuter: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        range: Sequence[float | str | core.ExprRef | dict[str, Any]]
        | str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        reverse: bool | UndefinedType = Undefined,
        round: bool | UndefinedType = Undefined,
        scheme: str
        | core.SchemeParams
        | SchemeParamsKwds
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        type: ScaleType_T | UndefinedType = Undefined,
        viewport: Sequence[float] | None | UndefinedType = Undefined,
        zero: bool | UndefinedType = Undefined,
        zoom: bool | core.ZoomParams | ZoomParamsKwds | UndefinedType = Undefined,
    ) -> Self:
        """Return a channel with a scale configuration.

        Args:
            align (float): The alignment of the steps within the scale range. This value must lie in the range ``[0,1]``. A value of ``0.5`` indicates that the steps should be centered within the range. A value of ``0`` or ``1`` may be used to shift the bands to one side, say to position them adjacent to an axis. __Default value:__ ``0.5``
            assembly (str | UrlGenomeDefinition | dict[str, Any] | InlineGenomeDefinition): Genome assembly definition for locus scales. This can be: - A string reference to a named assembly (built-in or root-configured). - An inline anonymous assembly that defines either ``contigs`` or ``url``. If undefined, the default genome from the genome store is used.
            base (float): The logarithm base of the ``log`` scale (default ``10``).
            bins (Sequence[float]): An array of bin boundaries over the scale domain. If provided, axes and legends will use the bin boundaries to inform the choice of tick marks and text labels.
            clamp (bool): If ``true``, values that exceed the data domain are clamped to either the minimum or maximum range value __Default value:__ derived from the Vega-Lite scale config's ``clamp`` (``true`` by default).
            constant (float): A constant determining the slope of the symlog function around zero. Only used for ``symlog`` scales. __Default value:__ ``1``
            domain (ScalarDomain_T | Sequence[ChromosomalLocus | dict[str, Any]] | SelectionDomainRef | dict[str, Any] | ViewportDomainRef | ExprRef | Sequence[float | str | bool | ExprRef | dict[str, Any]]): Customized domain values. For quantitative fields, ``domain`` can take the form of a two-element array with minimum and maximum values. Vega-Lite piecewise scales can be created by providing a ``domain`` with more than two entries. For ordinal and nominal fields, ``domain`` can be an array that lists valid input values. The domain can also be defined by an expression reference that evaluates to the domain array. Array elements may also be expression references. All parameter names referenced by a scale, including selection-domain parameters, resolve from the view that owns the scale resolution. For a shared scale, declare controlling parameters on that owning composed view or an ancestor.
            domainMax (float): Sets the maximum value in the scale domain, overriding the ``domain`` property. This property is only intended for use with scales having continuous domains.
            domainMid (float): Inserts a single mid-point value into a two-element domain. The mid-point value must lie between the domain minimum and maximum values. This property can be useful for setting a midpoint for Vega-Lite diverging color scales. The domainMid property is only intended for use with scales supporting continuous, piecewise domains.
            domainMin (float): Sets the minimum value in the scale domain, overriding the domain property. This property is only intended for use with scales having continuous domains.
            domainTransition (bool): Controls whether domain updates are applied immediately or with a smooth transition. Set this to ``false`` to apply domain updates immediately. The default is ``true``, except for domains that include ``ExprRef``s, which default to ``false`` unless overridden. __Default value:__ ``true``, except ``false`` for ``ExprRef``-driven domains.
            exponent (float): The exponent of the ``pow`` scale.
            gapPositions (Sequence[str | float | bool] | Literal['chromosomes'] | ExprRef | dict[str, Any] | None): Boundaries before which to insert grouping gaps on positional band, point, index, or locus scales. For band/point scales, list domain category values; numeric categories are values, not ranks. Missing or first categories add no gap. Index/locus cuts use numeric coordinates: 10 separates bands 9 and 10. ``"chromosomes"`` inserts gaps between the assembly's chromosomes. Positions are deduplicated in domain order. An expression may return an array or null. Constant null or an empty array completely disables grouping gaps. __Default value:__ null.
            gapWidth (float | ExprRef | dict[str, Any] | None): Grouping gap width in CSS pixels, independent of zoom and device pixel ratio. An expression may return a nonnegative number or null. Constant zero or null completely disables grouping gaps. With step-based sizing, gaps add to plot size while the base step stays fixed. Band/point gaps do not support ``round: true``. Nested categorical offsets under a gapped band require an explicit offset range. On a step-sized axis, gap expressions must be independent of the resulting plot width or height. __Default value:__ 6 when gapPositions is supplied, otherwise 0.
            interpolate (ScaleInterpolate_T | ScaleInterpolateParams | ScaleInterpolateParamsKwds): The interpolation method for range values. By default, a general interpolator for numbers, dates, strings and colors (in HCL space) is used. For color ranges, this property allows interpolation in alternative color spaces. Legal values include ``rgb``, ``hsl``, ``hsl-long``, ``lab``, ``hcl``, ``hcl-long``, ``cubehelix`` and ``cubehelix-long`` ('-long' variants use longer paths in polar coordinate spaces). If object-valued, this property accepts an object with a string-valued type property and an optional numeric gamma property applicable to rgb and cubehelix interpolators. For more, see the d3-interpolate documentation. __Default value:__ ``hcl``
            name (str): The name of the scale. Names are optional but allow the scales to be referenced and found with the API.
            nice (bool | float | dict[str, Any]): Extending the domain so that it starts and ends on nice round values. This method typically modifies the scale’s domain, and may only extend the bounds to the nearest round value. Nicing is useful if the domain is computed from data and may be irregular. For example, for a domain of [0.201479…, 0.996679…], a nice domain might be [0.2, 1.0]. For quantitative scales such as linear, ``nice`` can be either a boolean flag or a number. If ``nice`` is a number, it will represent a desired tick count. This allows greater control over the step size used to extend the bounds, guaranteeing that the returned ticks will exactly cover the domain. __Default value:__ ``true`` for unbinned quantitative fields; ``false`` otherwise.
            numberingOffset (float): The offset added to data values when formatting tick labels on index and locus scales. This property does not transform data values. __Default value:__ ``0``
            padding (float | ExprRef | dict[str, Any]): For Vega-Lite continuous scales, expands the scale domain to accommodate the specified number of pixels on each of the scale range. The scale range must represent pixels for this parameter to function as intended. Padding adjustment is performed prior to all other adjustments, including the effects of the ``zero``, ``nice``, ``domainMin``, and ``domainMax`` properties. For Vega-Lite band scales, shortcut for setting ``paddingInner`` and ``paddingOuter`` to the same value. For Vega-Lite point scales, alias for ``paddingOuter``. Band and index scales accept expressions. When any padding value is an expression, explicit ``paddingInner`` and ``paddingOuter`` override ``padding``. __Default value:__ For continuous scales, derived from the Vega-Lite scale config's ``continuousPadding``. For band and point scales, see ``paddingInner`` and ``paddingOuter``. By default, Vega-Lite sets padding such that width/height = number of unique values * step.
            paddingInner (float | ExprRef | dict[str, Any]): The inner padding (spacing) within each band step of band scales, as a fraction of the step size. This value must lie in the range [0,1]. For point scale, this property is invalid as point scales do not have internal band widths (only step sizes between bands). Band and index scales accept expressions. __Default value:__ derived from the Vega-Lite scale config's ``bandPaddingInner``.
            paddingOuter (float | ExprRef | dict[str, Any]): The outer padding (spacing) at the ends of the range of band and point scales, as a fraction of the step size. This value must lie in the range [0,1]. Band and index scales accept expressions. __Default value:__ derived from the Vega-Lite scale config's ``bandPaddingOuter`` for band scales and ``pointPadding`` for point scales. By default, Vega-Lite sets outer padding such that width/height = number of unique values * step.
            range (Sequence[float | str | ExprRef | dict[str, Any]] | str | ExprRef | dict[str, Any]): The range of the scale. One of: - A string indicating a pre-defined named scale range from Vega-Lite (e.g., example, ``"symbol"``, or ``"diverging"``). - For Vega-Lite continuous scales, two-element array indicating minimum and maximum values, or an array with more than two entries for specifying a Vega-Lite piecewise scale. Array elements may also be expression references, which use the parameter scope of the view that owns the scale resolution. - For Vega-Lite discrete and Vega-Lite discretizing scales, an array of desired output values. Array elements may also be expression references, which use the parameter scope of the view that owns the scale resolution. - For ordinal scales, an expression reference that returns a non-empty array of strings or finite numbers. The expression uses the same parameter scope as range entry expressions. __Notes:__ 1) For color scales you can also specify a color ``scheme`` instead of ``range``. 2) Any directly specified ``range`` for ``x`` and ``y`` channels will be ignored. Range can be customized via the view's corresponding Vega-Lite size (``width`` and ``height``).
            reverse (bool): If true, reverses the order of the scale range. __Default value:__ ``false``.
            round (bool): If ``true``, rounds numeric output values to integers. This can be helpful for snapping to the pixel grid. __Default value:__ ``false``.
            scheme (str | SchemeParams | SchemeParamsKwds | ExprRef | dict[str, Any]): A string indicating a color Vega-Lite scheme name (e.g., ``"category10"`` or ``"blues"``) or a Vega-Lite scheme parameter object. Discrete color schemes may be used with Vega-Lite discrete or Vega-Lite discretizing scales. Continuous color schemes are intended for use with color scales. An expression reference can return the scheme name. The expression uses the parameter scope of the view that owns the scale resolution. For the full list of supported schemes, please refer to the Vega Scheme reference.
            type (ScaleType_T): The type of scale. GenomeSpy follows the Vega-Lite scale model; the links below refer to the Vega-Lite documentation: 1) **Continuous Scales** -- mapping continuous domains to continuous output ranges (``"linear"``, ``"pow"``, ``"sqrt"``, ``"symlog"``, ``"log"``, ``"time"``, ``"utc"``). 2) **Discrete Scales** -- mapping discrete domains to discrete (``"ordinal"``) or continuous (``"band"`` and ``"point"``) output ranges. 3) **Discretizing Scales** -- mapping continuous domains to discrete output ranges ``"bin-ordinal"``, ``"quantile"``, ``"quantize"`` and ``"threshold"``. GenomeSpy also provides index and locus scales for sequence and genomic coordinates. __Default value:__ please see the Vega-Lite scale type table.
            viewport (Sequence[float] | None): Initial and reset scale viewport for positional band or point scales, expressed as a half-open rank interval. Fractional endpoints allow smooth navigation. Intervals narrower than one category expand around their midpoint to span one category. The categorical domain retains its membership and order. Categorical zoom uses boolean ``zoom`` and is bounded by the full domain. This scale viewport differs from a layout viewport, which scrolls already-laid-out content using ``viewportWidth`` or ``viewportHeight``. __Default value:__ ``null``, fitting all categories.
            zero (bool): If ``true``, ensures that a zero baseline value is included in the scale domain. __Default value:__ ``true`` for x and y channels if the quantitative field is not binned and no custom ``domain`` is provided; ``false`` otherwise. __Note:__ Log scales do not support ``zero``.
            zoom (bool | ZoomParams | ZoomParamsKwds): Enable interactive zooming and panning on a positional scale. Band and point scales accept a boolean and navigate their scale viewport while retaining the full categorical domain. Continuous scales also accept zoom extent options. __Default value:__ ``true`` for index and locus scales; ``false`` otherwise.
        """
        defined = {
            "align": align,
            "assembly": assembly,
            "base": base,
            "bins": bins,
            "clamp": clamp,
            "constant": constant,
            "domain": domain,
            "domainMax": domainMax,
            "domainMid": domainMid,
            "domainMin": domainMin,
            "domainTransition": domainTransition,
            "exponent": exponent,
            "gapPositions": gapPositions,
            "gapWidth": gapWidth,
            "interpolate": interpolate,
            "name": name,
            "nice": nice,
            "numberingOffset": numberingOffset,
            "padding": padding,
            "paddingInner": paddingInner,
            "paddingOuter": paddingOuter,
            "range": range,
            "reverse": reverse,
            "round": round,
            "scheme": scheme,
            "type": type,
            "viewport": viewport,
            "zero": zero,
            "zoom": zoom,
        }
        defined = {key: item for key, item in defined.items() if item is not Undefined}
        return self._with_nested("scale", value, **defined)  # type: ignore[attr-defined, no-any-return]

    def title(
        self,
        value: str | None,
    ) -> Self:
        """Return a channel with ``title`` updated."""
        return self._with_property("title", value)  # type: ignore[attr-defined, no-any-return]

    def type(
        self,
        value: Type_T,
    ) -> Self:
        """Return a channel with ``type`` updated."""
        return self._with_property("type", value)  # type: ignore[attr-defined, no-any-return]


class ValueChannelMethodMixin:
    """Schema-derived methods for ``value`` channels."""

    def buildIndex(
        self,
        value: bool,
    ) -> Self:
        """Return a channel with ``buildIndex`` updated."""
        return self._with_property("buildIndex", value)  # type: ignore[attr-defined, no-any-return]

    def condition(
        self,
        value: Any,
    ) -> Self:
        """Return a channel with ``condition`` updated."""
        return self._with_property("condition", value)  # type: ignore[attr-defined, no-any-return]

    def description(
        self,
        value: str,
    ) -> Self:
        """Return a channel with ``description`` updated."""
        return self._with_property("description", value)  # type: ignore[attr-defined, no-any-return]

    def title(
        self,
        value: str | None,
    ) -> Self:
        """Return a channel with ``title`` updated."""
        return self._with_property("title", value)  # type: ignore[attr-defined, no-any-return]


class LocusChannelMethodMixin:
    """Schema-derived nested setters for locus channels."""

    def axis(
        self,
        value: core.GenomeAxis | GenomeAxisKwds | None | object = Undefined,
        /,
        *,
        chromGrid: bool | UndefinedType = Undefined,
        chromGridCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        chromGridColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        chromGridDash: Sequence[float] | UndefinedType = Undefined,
        chromGridDashOffset: float | UndefinedType = Undefined,
        chromGridFillEven: str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        chromGridFillOdd: str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        chromGridOpacity: float | UndefinedType = Undefined,
        chromGridWidth: float | UndefinedType = Undefined,
        chromLabelAlign: Align_T | UndefinedType = Undefined,
        chromLabelColor: str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        chromLabelFont: str | UndefinedType = Undefined,
        chromLabelFontSize: float | UndefinedType = Undefined,
        chromLabelFontStyle: FontStyle_T | UndefinedType = Undefined,
        chromLabelFontWeight: FontWeight_T | UndefinedType = Undefined,
        chromLabelPadding: float | UndefinedType = Undefined,
        chromLabels: bool | UndefinedType = Undefined,
        chromTickColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        chromTickDash: Sequence[float] | UndefinedType = Undefined,
        chromTickDashOffset: float | UndefinedType = Undefined,
        chromTickSize: float | UndefinedType = Undefined,
        chromTickWidth: float | UndefinedType = Undefined,
        chromTicks: bool | UndefinedType = Undefined,
        domain: bool | UndefinedType = Undefined,
        domainCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        domainColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        domainDash: Sequence[float] | UndefinedType = Undefined,
        domainDashOffset: float | UndefinedType = Undefined,
        domainWidth: float | UndefinedType = Undefined,
        extraValues: Sequence[float] | UndefinedType = Undefined,
        format: str | UndefinedType = Undefined,
        grid: bool | UndefinedType = Undefined,
        gridCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        gridColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        gridDash: Sequence[float] | UndefinedType = Undefined,
        gridDashOffset: float | UndefinedType = Undefined,
        gridOpacity: float | UndefinedType = Undefined,
        gridWidth: float | UndefinedType = Undefined,
        labelAlign: Align_T | UndefinedType = Undefined,
        labelAngle: float | UndefinedType = Undefined,
        labelBaseline: Baseline_T | UndefinedType = Undefined,
        labelColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        labelFlush: bool | float | UndefinedType = Undefined,
        labelFlushOffset: float | UndefinedType = Undefined,
        labelFont: str | UndefinedType = Undefined,
        labelFontSize: float | UndefinedType = Undefined,
        labelFontStyle: FontStyle_T | UndefinedType = Undefined,
        labelFontWeight: FontWeight_T | UndefinedType = Undefined,
        labelLimit: float | UndefinedType = Undefined,
        labelOverlap: bool
        | Literal["parity"]
        | Literal["greedy"]
        | UndefinedType = Undefined,
        labelPadding: float | UndefinedType = Undefined,
        labelSeparation: float | UndefinedType = Undefined,
        labelSqueeze: bool | UndefinedType = Undefined,
        labels: bool | UndefinedType = Undefined,
        maxExtent: float | UndefinedType = Undefined,
        minExtent: float | UndefinedType = Undefined,
        offset: float | UndefinedType = Undefined,
        orient: AxisOrient_T | UndefinedType = Undefined,
        placement: AxisPlacement_T | UndefinedType = Undefined,
        style: str | Sequence[str] | None | UndefinedType = Undefined,
        tickCap: Literal["butt", "round", "square"] | UndefinedType = Undefined,
        tickColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        tickCount: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        tickDash: Sequence[float] | UndefinedType = Undefined,
        tickDashOffset: float | UndefinedType = Undefined,
        tickEndpoints: bool | Literal["only"] | UndefinedType = Undefined,
        tickMinStep: float | UndefinedType = Undefined,
        tickSize: float | UndefinedType = Undefined,
        tickWidth: float | UndefinedType = Undefined,
        ticks: bool | UndefinedType = Undefined,
        title: str | None | UndefinedType = Undefined,
        titleColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        titleFit: Literal["point", "range"] | UndefinedType = Undefined,
        titleFont: str | UndefinedType = Undefined,
        titleFontSize: float | UndefinedType = Undefined,
        titleFontStyle: FontStyle_T | UndefinedType = Undefined,
        titleFontWeight: FontWeight_T | UndefinedType = Undefined,
        titleOpacity: float | UndefinedType = Undefined,
        titlePadding: float | UndefinedType = Undefined,
        values: Sequence[Any] | UndefinedType = Undefined,
        zindex: float | UndefinedType = Undefined,
    ) -> Self:
        """Return a locus channel with an axis configuration.

        Args:
            chromGrid (bool): A boolean flag indicating if chromosome grid lines should be included as part of the axis. __Default value:__ ``false``
            chromGridCap (Literal['butt', 'round', 'square']): The stroke cap for the chromosome grid line's ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            chromGridColor (str | ExprRef | dict[str, Any]): Color of grid lines. __Default value:__ ``lightgray``
            chromGridDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed chromosome grid mark lines.
            chromGridDashOffset (float): The pixel offset at which to start drawing with the chromosome grid mark dash array.
            chromGridFillEven (str | ExprRef | dict[str, Any]): Fill color of odd chromosomes. __Default value:__ (none)
            chromGridFillOdd (str | ExprRef | dict[str, Any]): Fill color of odd chromosomes. __Default value:__ (none)
            chromGridOpacity (float): The opacity of the chromosome grid lines. __Default value:__ ``1``
            chromGridWidth (float): Width of the chromosome grid lines. __Default value:__ ``1``
            chromLabelAlign (Align_T): Horizontal text alignment of chromosome name labels. __Default value:__ ``"left"``
            chromLabelColor (str | ExprRef | dict[str, Any]): Text color of chromosome name labels. __Default value:__ ``"black"``
            chromLabelFont (str): The font of chromosome name labels.
            chromLabelFontSize (float): Font size of chromosome name labels, in pixels. __Default value:__ ``13``
            chromLabelFontStyle (FontStyle_T): Font style of chromosome name labels. __Default value:__ ``"normal"``
            chromLabelFontWeight (FontWeight_T): Font weight of chromosome name labels. __Default value:__ ``"normal"``
            chromLabelPadding (float): The padding, in pixels, between chromosome boundary ticks and chromosome name labels. __Default value:__ ``7``
            chromLabels (bool): A boolean flag indicating if chromosome name labels should be included as part of the genome axis. __Default value:__ ``true``
            chromTickColor (str | ExprRef | dict[str, Any]): The color of chromosome boundary ticks. __Default value:__ ``"#989898"``
            chromTickDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed chromosome boundary ticks. __Default value:__ ``[4, 2]``
            chromTickDashOffset (float): The pixel offset at which to start drawing with the chromosome tick dash array. __Default value:__ ``1``
            chromTickSize (float): The size in pixels of chromosome boundary ticks. __Default value:__ ``18``
            chromTickWidth (float): The width, in pixels, of chromosome boundary ticks. __Default value:__ ``1``
            chromTicks (bool): A boolean flag indicating if chromosome boundary ticks should be included as part of the genome axis. __Default value:__ ``true``
            domain (bool): A boolean flag indicating if the domain (the axis baseline) should be included as part of the axis. __Default value:__ ``true``
            domainCap (Literal['butt', 'round', 'square']): The stroke cap for the domain line's ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            domainColor (str | ExprRef | dict[str, Any]): Color of axis domain line. __Default value:__ ``"gray"``.
            domainDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed domain lines.
            domainDashOffset (float): The pixel offset at which to start drawing with the domain dash array.
            domainWidth (float): Stroke width of axis domain line __Default value:__ ``1``
            extraValues (Sequence[float]): Additional tick and label values to include alongside automatically generated ticks on continuous scales. Values outside the visible scale range are omitted and duplicates are removed. During automatic overlap removal, these labels are reduced against other explicitly specified labels but take precedence over automatically generated labels. This property is ignored on discrete scales and when ``values`` is set.
            format (str): The format specifier pattern for axis labels. Must be a legal d3-format specifier.
            grid (bool): A boolean flag indicating if grid lines should be included as part of the axis. __Default value:__ ``false``
            gridCap (Literal['butt', 'round', 'square']): The stroke cap for the grid line's ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            gridColor (str | ExprRef | dict[str, Any]): Color of grid lines. __Default value:__ ``lightgray``
            gridDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed grid mark lines.
            gridDashOffset (float): The pixel offset at which to start drawing with the grid mark dash array.
            gridOpacity (float): The opacity of the grid lines. __Default value:__ ``1``
            gridWidth (float): Width of the grid lines. __Default value:__ ``1``
            labelAlign (Align_T): Horizontal text alignment of axis tick labels, overriding the default setting for the current axis orientation.
            labelAngle (float): The rotation angle of the axis labels. __Default value:__ ``-90`` for nominal and ordinal fields; ``0`` otherwise.
            labelBaseline (Baseline_T): Vertical text baseline of axis tick labels, overriding the default setting for the current axis orientation. One of ``"alphabetic"`` (default), ``"top"``, ``"middle"``, ``"bottom"``.
            labelColor (str | ExprRef | dict[str, Any]): The color of the tick label, can be in hex color code or regular color name.
            labelFlush (bool | float): Indicates whether labels near the beginning or end of the axis should be aligned flush with the scale range. A number specifies the endpoint distance threshold in pixels. ``true`` uses a threshold of one pixel. Flushing is supported for quantitative, index, and locus axes. By default, it is enabled for non-zoomable x axes of these types. On a zoomable x axis with a configured bounded zoom extent, ticks matching the extent boundaries are flushed while they remain visible. Other zoomable ticks and y-axis ticks are not flushed by default. Flushing supports label angles that are multiples of 90 degrees. The automatic behavior is disabled at other angles.
            labelFlushOffset (float): The number of pixels by which to move flush-adjusted labels outward from the axis range. __Default value:__ ``0``
            labelFont (str): The font of the tick label.
            labelFontSize (float): The font size of the label, in pixels.
            labelFontStyle (FontStyle_T): Font style of the title.
            labelFontWeight (FontWeight_T): Font weight of axis tick labels.
            labelLimit (float): Maximum text width of axis tick labels in pixels. Labels that exceed this width are shortened with an ellipsis before layout. Set ``0`` to disable truncation. __Default value:__ ``180``
            labelOverlap (bool | Literal['parity'] | Literal['greedy']): The strategy for removing overlapping axis labels. ``true`` uses the ``"parity"`` strategy. ``"parity"`` removes every other label until the remaining labels no longer overlap. ``"greedy"`` keeps each label that does not overlap the previously retained label. ``false`` disables overlap removal. By default, overlap removal uses ``"parity"`` for linear-like continuous scales and ``"greedy"`` for logarithmic and symlog scales. It is disabled for discrete scales. Overlap removal supports label angles that are multiples of 90 degrees. The automatic behavior is disabled at other angles.
            labelPadding (float): The padding, in pixels, between axis and text labels. __Default value:__ ``2``
            labelSeparation (float): The minimum separation, in pixels, between retained axis labels. __Default value:__ ``2``
            labelSqueeze (bool): Shrink each tick label uniformly to fit its band, accounting for label rotation. Supported only for band scales. Enables ranged text fitting and bypasses ``labelOverlap``, including an explicitly configured strategy. Labels stay aligned with their bands at viewport edges. Very small labels fade out using the text mark's normal fitting behavior. __Default value:__ ``false``
            labels (bool): A boolean flag indicating if labels should be included as part of the axis. __Default value:__ ``true``.
            maxExtent (float): The maximum extent in pixels that axis ticks and labels should use. This determines a maximum offset value for axis titles. __Default value:__ ``undefined``.
            minExtent (float): The minimum extent in pixels that axis ticks and labels should use. This determines a minimum offset value for axis titles. __Default value:__ ``30`` for y-axis; ``undefined`` for x-axis.
            offset (float): The orthogonal offset in pixels by which to displace the axis from its position along the edge of the chart.
            orient (AxisOrient_T): The orientation of the axis. One of ``"top"``, ``"bottom"``, ``"left"`` or ``"right"``. The orientation can be used to further specialize the axis type (e.g., a y axis oriented for the right edge of the chart). __Default value:__ ``"bottom"`` for x-axes and ``"left"`` for y-axes.
            placement (AxisPlacement_T): Placement of the axis relative to the plotting area. Outside axes reserve layout space outside the plot. Inside axes are mirrored into the plot and do not reserve external layout space. __Default value:__ ``"outside"``.
            style (str | Sequence[str] | None): Named style reference(s) resolved from ``config.style``. If an array is provided, later styles override earlier ones. Set to ``null`` to reset inherited axis styles.
            tickCap (Literal['butt', 'round', 'square']): The stroke cap for the tick lines' ending style. One of ``"butt"``, ``"round"`` or ``"square"``. __Default value:__ ``"butt"``
            tickColor (str | ExprRef | dict[str, Any]): The color of the axis's tick. __Default value:__ ``"gray"``
            tickCount (float | ExprRef | dict[str, Any]): A desired number of ticks, for axes visualizing quantitative scales. The resulting number may be different so that values are "nice" (multiples of ``2``, ``5``, ``10``) and lie within the underlying scale's range. An expression reference can use ``axisLength`` for the current length of the axis in pixels. For example, ``{ "expr": "ceil(axisLength / 40)" }`` requests one tick per 40 pixels. __Default value:__ an expression based on ``axisLength``
            tickDash (Sequence[float]): An array of alternating [stroke, space] lengths for dashed tick mark lines.
            tickDashOffset (float): The pixel offset at which to start drawing with the tick mark dash array.
            tickEndpoints (bool | Literal['only']): Add ticks at both ends of the current continuous scale domain without changing the domain. Set to ``"only"`` to show only the endpoints, omitting generated ticks and ``extraValues``. They update with the scale and take the same label priority as ``extraValues``. Use ``labelFlush: true`` to align their labels inward along the axis. Ignored on discrete scales and when ``values`` is set. __Default value:__ ``false``
            tickMinStep (float): The minimum desired step between axis ticks, in terms of scale domain values. For example, a value of ``1`` indicates that ticks should not be less than 1 unit apart. If ``tickMinStep`` is specified, the ``tickCount`` value will be adjusted, if necessary, to enforce the minimum step value.
            tickSize (float): The size in pixels of axis ticks. __Default value:__ ``5``
            tickWidth (float): The width, in pixels, of ticks. __Default value:__ ``1``
            ticks (bool): Boolean value that determines whether the axis should include ticks. __Default value:__ ``true``
            title (str | None): A title for the axis. By default, the title is derived from the encoding title, field, or expression. Set to ``null`` to remove it.
            titleColor (str | ExprRef | dict[str, Any]): Color of the title, can be in hex color code or regular color name.
            titleFit (Literal['point', 'range']): Fitting mode for the axis title. ``"point"`` anchors the title at the center of the axis without constraining its length. ``"range"`` constrains the title to the axis span using ranged text, allowing it to be squeezed to fit and kept visible inside scrollable viewports. __Default value:__ ``"point"``
            titleFont (str): Font of the title. (e.g., ``"Helvetica Neue"``).
            titleFontSize (float): Font size of the title.
            titleFontStyle (FontStyle_T): Font style of the title.
            titleFontWeight (FontWeight_T): Font weight of the title. This can be either a string (e.g ``"bold"``, ``"normal"``) or a number (``100``, ``200``, ``300``, ..., ``900`` where ``"normal"`` = ``400`` and ``"bold"`` = ``700``).
            titleOpacity (float): Opacity of the axis title.
            titlePadding (float): The padding, in pixels, between title and axis.
            values (Sequence[Any]): Explicitly set the visible axis tick and label values. During automatic overlap removal, these labels are reduced against each other but take precedence over automatically generated labels.
            zindex (float): Z-order of the axis relative to the view content. Values greater than ``0`` render after the view marks. Values less than or equal to ``0`` render before the marks. __Default value:__ ``0``, or ``10`` when the view content is clipped or scrollable.
        """
        defined = {
            "chromGrid": chromGrid,
            "chromGridCap": chromGridCap,
            "chromGridColor": chromGridColor,
            "chromGridDash": chromGridDash,
            "chromGridDashOffset": chromGridDashOffset,
            "chromGridFillEven": chromGridFillEven,
            "chromGridFillOdd": chromGridFillOdd,
            "chromGridOpacity": chromGridOpacity,
            "chromGridWidth": chromGridWidth,
            "chromLabelAlign": chromLabelAlign,
            "chromLabelColor": chromLabelColor,
            "chromLabelFont": chromLabelFont,
            "chromLabelFontSize": chromLabelFontSize,
            "chromLabelFontStyle": chromLabelFontStyle,
            "chromLabelFontWeight": chromLabelFontWeight,
            "chromLabelPadding": chromLabelPadding,
            "chromLabels": chromLabels,
            "chromTickColor": chromTickColor,
            "chromTickDash": chromTickDash,
            "chromTickDashOffset": chromTickDashOffset,
            "chromTickSize": chromTickSize,
            "chromTickWidth": chromTickWidth,
            "chromTicks": chromTicks,
            "domain": domain,
            "domainCap": domainCap,
            "domainColor": domainColor,
            "domainDash": domainDash,
            "domainDashOffset": domainDashOffset,
            "domainWidth": domainWidth,
            "extraValues": extraValues,
            "format": format,
            "grid": grid,
            "gridCap": gridCap,
            "gridColor": gridColor,
            "gridDash": gridDash,
            "gridDashOffset": gridDashOffset,
            "gridOpacity": gridOpacity,
            "gridWidth": gridWidth,
            "labelAlign": labelAlign,
            "labelAngle": labelAngle,
            "labelBaseline": labelBaseline,
            "labelColor": labelColor,
            "labelFlush": labelFlush,
            "labelFlushOffset": labelFlushOffset,
            "labelFont": labelFont,
            "labelFontSize": labelFontSize,
            "labelFontStyle": labelFontStyle,
            "labelFontWeight": labelFontWeight,
            "labelLimit": labelLimit,
            "labelOverlap": labelOverlap,
            "labelPadding": labelPadding,
            "labelSeparation": labelSeparation,
            "labelSqueeze": labelSqueeze,
            "labels": labels,
            "maxExtent": maxExtent,
            "minExtent": minExtent,
            "offset": offset,
            "orient": orient,
            "placement": placement,
            "style": style,
            "tickCap": tickCap,
            "tickColor": tickColor,
            "tickCount": tickCount,
            "tickDash": tickDash,
            "tickDashOffset": tickDashOffset,
            "tickEndpoints": tickEndpoints,
            "tickMinStep": tickMinStep,
            "tickSize": tickSize,
            "tickWidth": tickWidth,
            "ticks": ticks,
            "title": title,
            "titleColor": titleColor,
            "titleFit": titleFit,
            "titleFont": titleFont,
            "titleFontSize": titleFontSize,
            "titleFontStyle": titleFontStyle,
            "titleFontWeight": titleFontWeight,
            "titleOpacity": titleOpacity,
            "titlePadding": titlePadding,
            "values": values,
            "zindex": zindex,
        }
        defined = {key: item for key, item in defined.items() if item is not Undefined}
        return self._with_nested("axis", value, **defined)  # type: ignore[attr-defined, no-any-return]

    def scale(
        self,
        value: core.Scale | ScaleKwds | None | object = Undefined,
        /,
        *,
        align: float | UndefinedType = Undefined,
        assembly: str
        | core.UrlGenomeDefinition
        | dict[str, Any]
        | core.InlineGenomeDefinition
        | UndefinedType = Undefined,
        base: float | UndefinedType = Undefined,
        bins: Sequence[float] | UndefinedType = Undefined,
        clamp: bool | UndefinedType = Undefined,
        constant: float | UndefinedType = Undefined,
        domain: ScalarDomain_T
        | Sequence[core.ChromosomalLocus | dict[str, Any]]
        | core.SelectionDomainRef
        | dict[str, Any]
        | core.ViewportDomainRef
        | core.ExprRef
        | Sequence[float | str | bool | core.ExprRef | dict[str, Any]]
        | UndefinedType = Undefined,
        domainMax: float | UndefinedType = Undefined,
        domainMid: float | UndefinedType = Undefined,
        domainMin: float | UndefinedType = Undefined,
        domainTransition: bool | UndefinedType = Undefined,
        exponent: float | UndefinedType = Undefined,
        gapPositions: Sequence[str | float | bool]
        | Literal["chromosomes"]
        | core.ExprRef
        | dict[str, Any]
        | None
        | UndefinedType = Undefined,
        gapWidth: float
        | core.ExprRef
        | dict[str, Any]
        | None
        | UndefinedType = Undefined,
        interpolate: ScaleInterpolate_T
        | core.ScaleInterpolateParams
        | ScaleInterpolateParamsKwds
        | UndefinedType = Undefined,
        name: str | UndefinedType = Undefined,
        nice: bool | float | dict[str, Any] | UndefinedType = Undefined,
        numberingOffset: float | UndefinedType = Undefined,
        padding: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        paddingInner: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        paddingOuter: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
        range: Sequence[float | str | core.ExprRef | dict[str, Any]]
        | str
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        reverse: bool | UndefinedType = Undefined,
        round: bool | UndefinedType = Undefined,
        scheme: str
        | core.SchemeParams
        | SchemeParamsKwds
        | core.ExprRef
        | dict[str, Any]
        | UndefinedType = Undefined,
        type: ScaleType_T | UndefinedType = Undefined,
        viewport: Sequence[float] | None | UndefinedType = Undefined,
        zero: bool | UndefinedType = Undefined,
        zoom: bool | core.ZoomParams | ZoomParamsKwds | UndefinedType = Undefined,
    ) -> Self:
        """Return a locus channel with a scale configuration.

        Args:
            align (float): The alignment of the steps within the scale range. This value must lie in the range ``[0,1]``. A value of ``0.5`` indicates that the steps should be centered within the range. A value of ``0`` or ``1`` may be used to shift the bands to one side, say to position them adjacent to an axis. __Default value:__ ``0.5``
            assembly (str | UrlGenomeDefinition | dict[str, Any] | InlineGenomeDefinition): Genome assembly definition for locus scales. This can be: - A string reference to a named assembly (built-in or root-configured). - An inline anonymous assembly that defines either ``contigs`` or ``url``. If undefined, the default genome from the genome store is used.
            base (float): The logarithm base of the ``log`` scale (default ``10``).
            bins (Sequence[float]): An array of bin boundaries over the scale domain. If provided, axes and legends will use the bin boundaries to inform the choice of tick marks and text labels.
            clamp (bool): If ``true``, values that exceed the data domain are clamped to either the minimum or maximum range value __Default value:__ derived from the Vega-Lite scale config's ``clamp`` (``true`` by default).
            constant (float): A constant determining the slope of the symlog function around zero. Only used for ``symlog`` scales. __Default value:__ ``1``
            domain (ScalarDomain_T | Sequence[ChromosomalLocus | dict[str, Any]] | SelectionDomainRef | dict[str, Any] | ViewportDomainRef | ExprRef | Sequence[float | str | bool | ExprRef | dict[str, Any]]): Customized domain values. For quantitative fields, ``domain`` can take the form of a two-element array with minimum and maximum values. Vega-Lite piecewise scales can be created by providing a ``domain`` with more than two entries. For ordinal and nominal fields, ``domain`` can be an array that lists valid input values. The domain can also be defined by an expression reference that evaluates to the domain array. Array elements may also be expression references. All parameter names referenced by a scale, including selection-domain parameters, resolve from the view that owns the scale resolution. For a shared scale, declare controlling parameters on that owning composed view or an ancestor.
            domainMax (float): Sets the maximum value in the scale domain, overriding the ``domain`` property. This property is only intended for use with scales having continuous domains.
            domainMid (float): Inserts a single mid-point value into a two-element domain. The mid-point value must lie between the domain minimum and maximum values. This property can be useful for setting a midpoint for Vega-Lite diverging color scales. The domainMid property is only intended for use with scales supporting continuous, piecewise domains.
            domainMin (float): Sets the minimum value in the scale domain, overriding the domain property. This property is only intended for use with scales having continuous domains.
            domainTransition (bool): Controls whether domain updates are applied immediately or with a smooth transition. Set this to ``false`` to apply domain updates immediately. The default is ``true``, except for domains that include ``ExprRef``s, which default to ``false`` unless overridden. __Default value:__ ``true``, except ``false`` for ``ExprRef``-driven domains.
            exponent (float): The exponent of the ``pow`` scale.
            gapPositions (Sequence[str | float | bool] | Literal['chromosomes'] | ExprRef | dict[str, Any] | None): Boundaries before which to insert grouping gaps on positional band, point, index, or locus scales. For band/point scales, list domain category values; numeric categories are values, not ranks. Missing or first categories add no gap. Index/locus cuts use numeric coordinates: 10 separates bands 9 and 10. ``"chromosomes"`` inserts gaps between the assembly's chromosomes. Positions are deduplicated in domain order. An expression may return an array or null. Constant null or an empty array completely disables grouping gaps. __Default value:__ null.
            gapWidth (float | ExprRef | dict[str, Any] | None): Grouping gap width in CSS pixels, independent of zoom and device pixel ratio. An expression may return a nonnegative number or null. Constant zero or null completely disables grouping gaps. With step-based sizing, gaps add to plot size while the base step stays fixed. Band/point gaps do not support ``round: true``. Nested categorical offsets under a gapped band require an explicit offset range. On a step-sized axis, gap expressions must be independent of the resulting plot width or height. __Default value:__ 6 when gapPositions is supplied, otherwise 0.
            interpolate (ScaleInterpolate_T | ScaleInterpolateParams | ScaleInterpolateParamsKwds): The interpolation method for range values. By default, a general interpolator for numbers, dates, strings and colors (in HCL space) is used. For color ranges, this property allows interpolation in alternative color spaces. Legal values include ``rgb``, ``hsl``, ``hsl-long``, ``lab``, ``hcl``, ``hcl-long``, ``cubehelix`` and ``cubehelix-long`` ('-long' variants use longer paths in polar coordinate spaces). If object-valued, this property accepts an object with a string-valued type property and an optional numeric gamma property applicable to rgb and cubehelix interpolators. For more, see the d3-interpolate documentation. __Default value:__ ``hcl``
            name (str): The name of the scale. Names are optional but allow the scales to be referenced and found with the API.
            nice (bool | float | dict[str, Any]): Extending the domain so that it starts and ends on nice round values. This method typically modifies the scale’s domain, and may only extend the bounds to the nearest round value. Nicing is useful if the domain is computed from data and may be irregular. For example, for a domain of [0.201479…, 0.996679…], a nice domain might be [0.2, 1.0]. For quantitative scales such as linear, ``nice`` can be either a boolean flag or a number. If ``nice`` is a number, it will represent a desired tick count. This allows greater control over the step size used to extend the bounds, guaranteeing that the returned ticks will exactly cover the domain. __Default value:__ ``true`` for unbinned quantitative fields; ``false`` otherwise.
            numberingOffset (float): The offset added to data values when formatting tick labels on index and locus scales. This property does not transform data values. __Default value:__ ``0``
            padding (float | ExprRef | dict[str, Any]): For Vega-Lite continuous scales, expands the scale domain to accommodate the specified number of pixels on each of the scale range. The scale range must represent pixels for this parameter to function as intended. Padding adjustment is performed prior to all other adjustments, including the effects of the ``zero``, ``nice``, ``domainMin``, and ``domainMax`` properties. For Vega-Lite band scales, shortcut for setting ``paddingInner`` and ``paddingOuter`` to the same value. For Vega-Lite point scales, alias for ``paddingOuter``. Band and index scales accept expressions. When any padding value is an expression, explicit ``paddingInner`` and ``paddingOuter`` override ``padding``. __Default value:__ For continuous scales, derived from the Vega-Lite scale config's ``continuousPadding``. For band and point scales, see ``paddingInner`` and ``paddingOuter``. By default, Vega-Lite sets padding such that width/height = number of unique values * step.
            paddingInner (float | ExprRef | dict[str, Any]): The inner padding (spacing) within each band step of band scales, as a fraction of the step size. This value must lie in the range [0,1]. For point scale, this property is invalid as point scales do not have internal band widths (only step sizes between bands). Band and index scales accept expressions. __Default value:__ derived from the Vega-Lite scale config's ``bandPaddingInner``.
            paddingOuter (float | ExprRef | dict[str, Any]): The outer padding (spacing) at the ends of the range of band and point scales, as a fraction of the step size. This value must lie in the range [0,1]. Band and index scales accept expressions. __Default value:__ derived from the Vega-Lite scale config's ``bandPaddingOuter`` for band scales and ``pointPadding`` for point scales. By default, Vega-Lite sets outer padding such that width/height = number of unique values * step.
            range (Sequence[float | str | ExprRef | dict[str, Any]] | str | ExprRef | dict[str, Any]): The range of the scale. One of: - A string indicating a pre-defined named scale range from Vega-Lite (e.g., example, ``"symbol"``, or ``"diverging"``). - For Vega-Lite continuous scales, two-element array indicating minimum and maximum values, or an array with more than two entries for specifying a Vega-Lite piecewise scale. Array elements may also be expression references, which use the parameter scope of the view that owns the scale resolution. - For Vega-Lite discrete and Vega-Lite discretizing scales, an array of desired output values. Array elements may also be expression references, which use the parameter scope of the view that owns the scale resolution. - For ordinal scales, an expression reference that returns a non-empty array of strings or finite numbers. The expression uses the same parameter scope as range entry expressions. __Notes:__ 1) For color scales you can also specify a color ``scheme`` instead of ``range``. 2) Any directly specified ``range`` for ``x`` and ``y`` channels will be ignored. Range can be customized via the view's corresponding Vega-Lite size (``width`` and ``height``).
            reverse (bool): If true, reverses the order of the scale range. __Default value:__ ``false``.
            round (bool): If ``true``, rounds numeric output values to integers. This can be helpful for snapping to the pixel grid. __Default value:__ ``false``.
            scheme (str | SchemeParams | SchemeParamsKwds | ExprRef | dict[str, Any]): A string indicating a color Vega-Lite scheme name (e.g., ``"category10"`` or ``"blues"``) or a Vega-Lite scheme parameter object. Discrete color schemes may be used with Vega-Lite discrete or Vega-Lite discretizing scales. Continuous color schemes are intended for use with color scales. An expression reference can return the scheme name. The expression uses the parameter scope of the view that owns the scale resolution. For the full list of supported schemes, please refer to the Vega Scheme reference.
            type (ScaleType_T): The type of scale. GenomeSpy follows the Vega-Lite scale model; the links below refer to the Vega-Lite documentation: 1) **Continuous Scales** -- mapping continuous domains to continuous output ranges (``"linear"``, ``"pow"``, ``"sqrt"``, ``"symlog"``, ``"log"``, ``"time"``, ``"utc"``). 2) **Discrete Scales** -- mapping discrete domains to discrete (``"ordinal"``) or continuous (``"band"`` and ``"point"``) output ranges. 3) **Discretizing Scales** -- mapping continuous domains to discrete output ranges ``"bin-ordinal"``, ``"quantile"``, ``"quantize"`` and ``"threshold"``. GenomeSpy also provides index and locus scales for sequence and genomic coordinates. __Default value:__ please see the Vega-Lite scale type table.
            viewport (Sequence[float] | None): Initial and reset scale viewport for positional band or point scales, expressed as a half-open rank interval. Fractional endpoints allow smooth navigation. Intervals narrower than one category expand around their midpoint to span one category. The categorical domain retains its membership and order. Categorical zoom uses boolean ``zoom`` and is bounded by the full domain. This scale viewport differs from a layout viewport, which scrolls already-laid-out content using ``viewportWidth`` or ``viewportHeight``. __Default value:__ ``null``, fitting all categories.
            zero (bool): If ``true``, ensures that a zero baseline value is included in the scale domain. __Default value:__ ``true`` for x and y channels if the quantitative field is not binned and no custom ``domain`` is provided; ``false`` otherwise. __Note:__ Log scales do not support ``zero``.
            zoom (bool | ZoomParams | ZoomParamsKwds): Enable interactive zooming and panning on a positional scale. Band and point scales accept a boolean and navigate their scale viewport while retaining the full categorical domain. Continuous scales also accept zoom extent options. __Default value:__ ``true`` for index and locus scales; ``false`` otherwise.
        """
        defined = {
            "align": align,
            "assembly": assembly,
            "base": base,
            "bins": bins,
            "clamp": clamp,
            "constant": constant,
            "domain": domain,
            "domainMax": domainMax,
            "domainMid": domainMid,
            "domainMin": domainMin,
            "domainTransition": domainTransition,
            "exponent": exponent,
            "gapPositions": gapPositions,
            "gapWidth": gapWidth,
            "interpolate": interpolate,
            "name": name,
            "nice": nice,
            "numberingOffset": numberingOffset,
            "padding": padding,
            "paddingInner": paddingInner,
            "paddingOuter": paddingOuter,
            "range": range,
            "reverse": reverse,
            "round": round,
            "scheme": scheme,
            "type": type,
            "viewport": viewport,
            "zero": zero,
            "zoom": zoom,
        }
        defined = {key: item for key, item in defined.items() if item is not Undefined}
        return self._with_nested("scale", value, **defined)  # type: ignore[attr-defined, no-any-return]


def locus(
    chrom: FieldName_T,
    pos: FieldName_T | None = None,
    /,
    *,
    axis: core.GenomeAxis | GenomeAxisKwds | None | UndefinedType = Undefined,
    band: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    offset: float | UndefinedType = Undefined,
    resolutionChannel: ChannelWithScale_T | UndefinedType = Undefined,
    scale: core.Scale | ScaleKwds | None | UndefinedType = Undefined,
    title: str | None | UndefinedType = Undefined,
) -> LocusChannel:
    """Create a GenomeSpy chromosomal locus channel definition.

    Args:
        axis (GenomeAxis | GenomeAxisKwds | None): An object defining properties of axis's gridlines, ticks and labels. If ``null``, the axis for the encoding channel will be removed. __Default value:__ If undefined, default axis properties are applied. __See also:__ ``axis`` documentation.
        band (float): Relative position on band scale. For example, the marks will be positioned at the beginning of the band if set to ``0``, and at the middle of the band if set to ``0.5``.
        description (str): A description of the encoded position. Can be used for documentation and to explain the meaning of the channel mapping.
        domainInert (bool): Whether the field or evaluated expr should be excluded from the scale's domain. Prefer the view-level ``domainInert`` when an entire subtree should be excluded. **Default value:** ``false``
        offset (float): An offset or offsets that allow for adjusting the numbering base. The offset is subtracted from the positions. GenomeSpy uses internally zero-based indexing with half-open intervals. UCSC-based formats (BED, etc.) generally use this scheme. However, for example, VCF files use one-based indexing and must be adjusted by setting the offset to ``1``. **Default:** ``0``
        resolutionChannel (ChannelWithScale_T): An alternative channel for scale resolution. This is mainly for internal use and allows using ``color`` channel to resolve ``fill`` and ``stroke`` channels under certain circumstances.
        scale (Scale | ScaleKwds | None): An object defining properties of the channel's scale, which is the function that transforms values in the data domain (numbers, dates, strings, etc) to visual values (pixels, colors, sizes) of the encoding channels. If ``null``, the scale will be disabled and the data value will be directly encoded. __Default value:__ If undefined, default scale properties are applied. __See also:__ ``scale`` documentation.
        title (str | None): A title for the field. If ``null``, the title will be removed.
    """
    properties = {
        "axis": axis,
        "band": band,
        "description": description,
        "domainInert": domainInert,
        "offset": offset,
        "resolutionChannel": resolutionChannel,
        "scale": scale,
        "title": title,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    definition: dict[str, Any] = {"chrom": chrom, "type": "locus", **defined}
    if pos is not None:
        definition["pos"] = pos
    from genome_spy.channels import LocusChannel

    return LocusChannel(definition)


def Locus(
    chrom: FieldName_T,
    pos: FieldName_T | None = None,
    /,
    *,
    axis: core.GenomeAxis | GenomeAxisKwds | None | UndefinedType = Undefined,
    band: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    domainInert: bool | UndefinedType = Undefined,
    offset: float | UndefinedType = Undefined,
    resolutionChannel: ChannelWithScale_T | UndefinedType = Undefined,
    scale: core.Scale | ScaleKwds | None | UndefinedType = Undefined,
    title: str | None | UndefinedType = Undefined,
) -> LocusChannel:
    """Create a GenomeSpy chromosomal locus channel definition.

    Args:
        axis (GenomeAxis | GenomeAxisKwds | None): An object defining properties of axis's gridlines, ticks and labels. If ``null``, the axis for the encoding channel will be removed. __Default value:__ If undefined, default axis properties are applied. __See also:__ ``axis`` documentation.
        band (float): Relative position on band scale. For example, the marks will be positioned at the beginning of the band if set to ``0``, and at the middle of the band if set to ``0.5``.
        description (str): A description of the encoded position. Can be used for documentation and to explain the meaning of the channel mapping.
        domainInert (bool): Whether the field or evaluated expr should be excluded from the scale's domain. Prefer the view-level ``domainInert`` when an entire subtree should be excluded. **Default value:** ``false``
        offset (float): An offset or offsets that allow for adjusting the numbering base. The offset is subtracted from the positions. GenomeSpy uses internally zero-based indexing with half-open intervals. UCSC-based formats (BED, etc.) generally use this scheme. However, for example, VCF files use one-based indexing and must be adjusted by setting the offset to ``1``. **Default:** ``0``
        resolutionChannel (ChannelWithScale_T): An alternative channel for scale resolution. This is mainly for internal use and allows using ``color`` channel to resolve ``fill`` and ``stroke`` channels under certain circumstances.
        scale (Scale | ScaleKwds | None): An object defining properties of the channel's scale, which is the function that transforms values in the data domain (numbers, dates, strings, etc) to visual values (pixels, colors, sizes) of the encoding channels. If ``null``, the scale will be disabled and the data value will be directly encoded. __Default value:__ If undefined, default scale properties are applied. __See also:__ ``scale`` documentation.
        title (str | None): A title for the field. If ``null``, the title will be removed.
    """
    properties = {
        "axis": axis,
        "band": band,
        "description": description,
        "domainInert": domainInert,
        "offset": offset,
        "resolutionChannel": resolutionChannel,
        "scale": scale,
        "title": title,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    definition: dict[str, Any] = {"chrom": chrom, "type": "locus", **defined}
    if pos is not None:
        definition["pos"] = pos
    from genome_spy.channels import LocusChannel

    return LocusChannel(definition)


def compare(
    field: Sequence[Field_T] | Field_T | None = None,
    *,
    order: Sequence[SortOrder_T] | SortOrder_T | None = None,
) -> core.CompareParams:
    """Create a sort/compare definition.

    Args:
        field (Sequence[Field_T] | Field_T): The field(s) to sort by
        order (Sequence[SortOrder_T] | SortOrder_T): The order(s) to use: ``"ascending"`` (default), ``"descending"``.
    """
    properties = {"field": field, "order": order}
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not None
    }
    return core.CompareParams(**defined)


class DatumType(DatumExpression):
    """Build datum expressions or constant-datum channels."""

    def __call__(
        self,
        datum: Scalar_T | core.ExprRef | dict[str, Any],
        /,
        *,
        axis: core.GenomeAxis | GenomeAxisKwds | None | UndefinedType = Undefined,
        band: float | UndefinedType = Undefined,
        buildIndex: bool | UndefinedType = Undefined,
        condition: Any | UndefinedType = Undefined,
        description: str | UndefinedType = Undefined,
        domainInert: bool | UndefinedType = Undefined,
        format: str | UndefinedType = Undefined,
        resolutionChannel: ChannelWithScale_T | UndefinedType = Undefined,
        scale: Any | UndefinedType = Undefined,
        title: str | None | UndefinedType = Undefined,
        type: Type_T | UndefinedType = Undefined,
    ) -> DatumChannel:
        """Create a constant-datum encoding channel.

        Args:
            axis (GenomeAxis | GenomeAxisKwds | None): An object defining properties of axis's gridlines, ticks and labels. If ``null``, the axis for the encoding channel will be removed. __Default value:__ If undefined, default axis properties are applied. __See also:__ ``axis`` documentation.
            band (float): Relative position on band scale. For example, the marks will be positioned at the beginning of the band if set to ``0``, and at the middle of the band if set to ``0.5``.
            buildIndex (bool): Builds and index for efficient rendering of subsets of the data. This setting is useful when rendering large amounts of data and often only a small subset of the data is visible. An example of such a situation is a scatter plot spanning the whole genome. This setting implicitly sorts the data by the field assigned on the ``x`` channel.
            condition (Any): One or more value definition(s) with a parameter. __Note:__ A field definition's ``condition`` property can only contain conditional value definitions since GenomeSpy only allows at most one encoded field per encoding channel.
            datum (Scalar_T | ExprRef | dict[str, Any]): A constant value in data domain.
            description (str): A description of the encoded datum. Can be used for documentation and to explain the meaning of the channel mapping.
            domainInert (bool): Whether the field or evaluated expr should be excluded from the scale's domain. Prefer the view-level ``domainInert`` when an entire subtree should be excluded. **Default value:** ``false``
            format (str): When used with the default ``"number"`` format type, the text formatting pattern for labels of guides (axes, legends, headers) and text marks. - If the format type is ``"number"`` (e.g., for quantitative fields), this is D3's number format pattern. See the Vega-Lite format documentation for more examples.
            resolutionChannel (ChannelWithScale_T): An alternative channel for scale resolution. This is mainly for internal use and allows using ``color`` channel to resolve ``fill`` and ``stroke`` channels under certain circumstances.
            scale (Any): An object defining properties of the channel's scale, which is the function that transforms values in the data domain (numbers, dates, strings, etc) to visual values (pixels, colors, sizes) of the encoding channels. If ``null``, the scale will be disabled and the data value will be directly encoded. __Default value:__ If undefined, default scale properties are applied. __See also:__ ``scale`` documentation.
            title (str | None): A title for the field. If ``null``, the title will be removed.
            type (Type_T): Schema-defined ``type`` property.
        """
        properties = {
            "datum": datum,
            "axis": axis,
            "band": band,
            "buildIndex": buildIndex,
            "condition": condition,
            "description": description,
            "domainInert": domainInert,
            "format": format,
            "resolutionChannel": resolutionChannel,
            "scale": scale,
            "title": title,
            "type": type,
        }
        defined = {
            key: value for key, value in properties.items() if value is not Undefined
        }
        from genome_spy.channels import DatumChannel

        return DatumChannel(defined)


datum = DatumType()


def value(
    value: Any,
    /,
    *,
    buildIndex: bool | UndefinedType = Undefined,
    condition: Any | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    title: str | None | UndefinedType = Undefined,
) -> ValueChannel:
    """Create a constant-value encoding channel.

    Args:
        buildIndex (bool): Builds and index for efficient rendering of subsets of the data. This setting is useful when rendering large amounts of data and often only a small subset of the data is visible. An example of such a situation is a scatter plot spanning the whole genome. This setting implicitly sorts the data by the field assigned on the ``x`` channel.
        condition (Any): A field definition or one or more value definition(s) with a parameter predicate.
        description (str): A description of the encoded value. Can be used for documentation and to explain the meaning of the channel mapping.
        title (str | None): A title for the field. If ``null``, the title will be removed.
        value (Any): A constant value in visual domain (e.g., ``"red"`` / ``"#0099ff"``, values between ``0`` to ``1`` for opacity).
    """
    properties = {
        "value": value,
        "buildIndex": buildIndex,
        "condition": condition,
        "description": description,
        "title": title,
    }
    defined = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    from genome_spy.channels import ValueChannel

    return ValueChannel(defined)


_PARAMETER_TYPES = (
    core.Parameter,
    core.PlainValueParameter,
    core.TransitionedValueParameter,
    core.PlainExprParameter,
    core.TransitionedExprParameter,
    core.DebouncedExprParameter,
    core.PositionalIntervalSelectionParameter,
    core.GradientIntervalSelectionParameterColor,
    core.GradientIntervalSelectionParameterFill,
    core.GradientIntervalSelectionParameterStroke,
    core.RecordSelectionParameter,
    core.CategorySelectionParameterX,
    core.CategorySelectionParameterY,
    core.CategorySelectionParameterColor,
    core.CategorySelectionParameterFill,
    core.CategorySelectionParameterStroke,
    core.CategorySelectionParameterShape,
    core.RulerParameter,
    core.VariableParameter,
    core.ValueParameter,
    core.ExprParameter,
    core.SelectionParameter,
    core.IntervalSelectionParameter,
)
_SELECTION_PARAMETER_TYPES = (
    core.PositionalIntervalSelectionParameter,
    core.GradientIntervalSelectionParameterColor,
    core.GradientIntervalSelectionParameterFill,
    core.GradientIntervalSelectionParameterStroke,
    core.RecordSelectionParameter,
    core.CategorySelectionParameterX,
    core.CategorySelectionParameterY,
    core.CategorySelectionParameterColor,
    core.CategorySelectionParameterFill,
    core.CategorySelectionParameterStroke,
    core.CategorySelectionParameterShape,
)


@overload
def param(
    name: str | None = None,
    /,
    *,
    bind: core.BindCheckbox
    | BindCheckboxKwds
    | core.BindRadioSelect
    | BindRadioSelectKwds
    | core.BindRange
    | BindRangeKwds
    | core.BindInput
    | BindInputKwds
    | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: Any | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    transition: core.LerpTransition | dict[str, Any],
    value: float,
    bind: core.BindCheckbox
    | BindCheckboxKwds
    | core.BindRadioSelect
    | BindRadioSelectKwds
    | core.BindRange
    | BindRangeKwds
    | core.BindInput
    | BindInputKwds
    | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    expr: str | ExpressionOperand,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    expr: str | ExpressionOperand,
    transition: core.LerpTransition | dict[str, Any],
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    debounce: float,
    expr: str | ExpressionOperand,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    select: Literal["interval"] | dict[str, Any],
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: core.SelectionInitIntervalMapping
    | dict[str, Any]
    | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    bind: Literal["legend"],
    select: dict[str, Any],
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: dict[str, Any] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    select: Literal["point"] | dict[str, Any],
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    select: dict[str, Any],
    bind: Literal["legend"] | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: Sequence[dict[str, Any]] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


@overload
def param(
    name: str | None = None,
    /,
    *,
    ruler: core.RulerConfig | RulerConfigKwds,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: core.RulerInitMapping | dict[str, Any] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter: ...


def param(
    name: str | None = None,
    /,
    *,
    bind: core.BindCheckbox
    | BindCheckboxKwds
    | core.BindRadioSelect
    | BindRadioSelectKwds
    | core.BindRange
    | BindRangeKwds
    | core.BindInput
    | BindInputKwds
    | Literal["legend"]
    | UndefinedType = Undefined,
    debounce: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    expr: str | ExpressionOperand | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    ruler: core.RulerConfig | RulerConfigKwds | UndefinedType = Undefined,
    select: Literal["interval"]
    | dict[str, Any]
    | dict[str, Any]
    | Literal["point"]
    | dict[str, Any]
    | UndefinedType = Undefined,
    transition: core.LerpTransition | dict[str, Any] | UndefinedType = Undefined,
    value: Any | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter:
    """Create a reusable GenomeSpy parameter handle.

    The overloads and accepted properties are generated from the
    concrete leaves of GenomeSpy's ``Parameter`` union.

    Args:
        name: Parameter name. A stable name is generated when omitted.
        bind: Binds the parameter to an external input element such as a slider, selection list or radio button group.
        debounce: Delays publication until the expression dependencies have remained unchanged for the specified number of milliseconds. The initial value is published immediately.
        description: A description of the parameter. Can be used for documentation and to explain the meaning of the control or selection.
        expr: An expression for the value of the parameter. This expression may include other parameters, in which case the parameter will automatically update in response to upstream parameter changes.
        persist: Whether the parameter should be persisted in bookmarks and provenance. This primarily affects GenomeSpy App behavior. Set to ``false`` for ephemeral params (e.g., hover selections) or when the selection cannot be persisted due to missing ``encoding.key``. __Default value:__ ``true``
        push: Reuses the nearest same-named parameter in an ancestor scope and writes updates to it. Declare the target parameter on the ancestor first. This is useful when interaction in a child view updates state owned by a composed view, such as a parameter that controls a shared scale.
        ruler: Tracks a domain coordinate and displays it as a ruler in compatible views.
        select: Determines the default event processing and data query for the selection. GenomeSpy supports two selection types, following the Vega-Lite model: - ``"point"`` -- to select multiple discrete data values; the first value is selected on ``click`` and additional values toggled on shift-click. - ``"interval"`` -- to select a continuous range of data values on ``drag``.
        transition: Smoothly follows numeric target values.
        value: The initial value of the parameter. __Default value:__ ``undefined``
        empty: Whether an empty selection matches as a predicate.

    Returns:
        A reusable parameter handle.

    Raises:
        TypeError: If the arguments match no unique parameter branch.

    Example:
        >>> param("cutoff", value=0.5).param.to_dict()
        {'name': 'cutoff', 'value': 0.5}
    """
    from genome_spy._parameters import _make_parameter

    return _make_parameter(
        name,
        bind=bind,
        debounce=debounce,
        description=description,
        expr=expr,
        persist=persist,
        push=push,
        ruler=ruler,
        select=select,
        transition=transition,
        value=value,
        _variants=(
            core.PlainValueParameter,
            core.TransitionedValueParameter,
            core.PlainExprParameter,
            core.TransitionedExprParameter,
            core.DebouncedExprParameter,
            core.PositionalIntervalSelectionParameter,
            core.GradientIntervalSelectionParameterColor,
            core.GradientIntervalSelectionParameterFill,
            core.GradientIntervalSelectionParameterStroke,
            core.RecordSelectionParameter,
            core.CategorySelectionParameterX,
            core.CategorySelectionParameterY,
            core.CategorySelectionParameterColor,
            core.CategorySelectionParameterFill,
            core.CategorySelectionParameterStroke,
            core.CategorySelectionParameterShape,
            core.RulerParameter,
        ),
        empty=empty,
    )


def ruler(
    name: str | None = None,
    /,
    *,
    clear: RulerClear_T | UndefinedType = Undefined,
    disabled: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    display: RulerDisplay_T | UndefinedType = Undefined,
    encodings: Sequence[PrimaryPositionalChannel_T] | UndefinedType = Undefined,
    extent: RulerExtent_T | UndefinedType = Undefined,
    mark: core.RulerMarkConfig | RulerMarkConfigKwds | UndefinedType = Undefined,
    on: RulerEventType_T
    | core.RulerEventConfig
    | RulerEventConfigKwds
    | str
    | UndefinedType = Undefined,
    snap: RulerSnap_T | UndefinedType = Undefined,
    source: RulerSource_T | UndefinedType = Undefined,
    touchDrag: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: core.RulerInitMapping | dict[str, Any] | UndefinedType = Undefined,
) -> Parameter:
    """Create a GenomeSpy ``ruler`` parameter.

    Args:
        name: Parameter name. A stable name is generated when omitted.
        clear: Event that clears the ruler, or ``false`` to keep the current value. On touchscreens, ``"mouseup"`` shows the ruler during a drag and clears it on release or cancellation. __Default value:__ ``"mouseleave"`` for ``on: "mousemove"``, otherwise ``false``.
        disabled: Clears the coordinate and ignores tracking events while true. Expressions resolve where the ruler is declared. Re-enabling waits for the next pointer or viewport event; it does not restore the initial value. With ``push: "outer"``, other enabled bindings can still update the shared coordinate. __Default value:__ ``false``
        display: How the ruler is drawn for snapped index or locus coordinates. ``"line"`` draws at the coordinate. ``"center"`` draws at the center of the coordinate band. ``"band"`` draws a rectangle covering the coordinate band. ``"none"`` tracks the ruler value without drawing a guide. __Default value:__ ``"center"`` for snapped index and locus scales, otherwise ``"line"``.
        encodings: Positional channels whose domain coordinates are tracked by the ruler. __Default value:__ ``["x"]``
        extent: Visual extent of the ruler. ``"view"`` draws one guide per participating view. ``"container"`` draws one spanning guide when participating projections align. ``"auto"`` chooses a spanning guide only when it is safe. __Default value:__ ``"auto"``
        mark: Rule or band appearance. Expressions resolve in the scope where this ruler is declared, including when it uses ``push: "outer"``. Has no effect when ``display`` is ``"none"``.
        on: Event that updates a pointer-driven ruler. ``"mousemove"`` follows the pointer. ``"mousedown"`` updates on press and continues while dragging. Event filters can require modifier keys. __Default value:__ ``"mousemove"``
        snap: Quantization applied before writing the ruler value. ``"auto"`` snaps index and locus scales to integer coordinates. ``"integer"`` snaps all numeric coordinates. ``false`` keeps the original coordinate. __Default value:__ ``"auto"`` for index and locus scales, otherwise ``false``.
        source: Source of the ruler coordinate. ``"pointer"`` uses pointer events configured by ``on``. ``"viewport"`` tracks the center of the current viewport. __Default value:__ ``"pointer"``
        touchDrag: Enables one-finger dragging for pointer rulers, including on plots that support panning. An expression can read a bound parameter to switch between ruler dragging and panning. A brush takes priority when both can use the same drag. __Default value:__ ``true`` for ``"mousedown"`` with no event filter on a plot without a zoomable axis for panning, otherwise ``false``.
        description: A description of the parameter. Can be used for documentation and to explain the meaning of the control or selection.
        persist: Whether the parameter should be persisted in bookmarks and provenance. This primarily affects GenomeSpy App behavior. Set to ``false`` for ephemeral params (e.g., hover selections) or when the selection cannot be persisted due to missing ``encoding.key``. __Default value:__ ``true``
        push: Reuses the nearest same-named parameter in an ancestor scope and writes updates to it. Declare the target parameter on the ancestor first. This is useful when interaction in a child view updates state owned by a composed view, such as a parameter that controls a shared scale.
        value: Initial ruler value.

    Returns:
        A reusable parameter handle.

    Raises:
        TypeError: If the generated parameter definition is invalid.

    Example:
        >>> ruler().param.to_dict(validate=False)
        {...}
    """
    config = core.RulerConfig(
        clear=clear,
        disabled=disabled,
        display=display,
        encodings=encodings,
        extent=extent,
        mark=mark,
        on=on,
        snap=snap,
        source=source,
        touchDrag=touchDrag,
    )
    from genome_spy._parameters import _make_parameter

    return _make_parameter(
        name,
        ruler=config,
        description=description,
        persist=persist,
        push=push,
        value=value,
        _variants=(core.RulerParameter,),
    )


def selection_interval(
    name: str | None = None,
    /,
    *,
    clear: DomEventType_T
    | core.EventConfig
    | EventConfigKwds
    | str
    | bool
    | UndefinedType = Undefined,
    encodings: Sequence[
        PrimaryPositionalChannel_T
        | Literal["color"]
        | Literal["fill"]
        | Literal["stroke"]
    ]
    | UndefinedType = Undefined,
    extent: SelectionExtent_T | UndefinedType = Undefined,
    mark: core.BrushConfig | dict[str, Any] | UndefinedType = Undefined,
    on: DomEventType_T
    | core.EventConfig
    | EventConfigKwds
    | str
    | UndefinedType = Undefined,
    touchDrag: bool | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    zoom: DomEventType_T
    | core.EventConfig
    | EventConfigKwds
    | str
    | bool
    | UndefinedType = Undefined,
    bind: Literal["legend"] | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: core.SelectionInitIntervalMapping
    | dict[str, Any]
    | dict[str, Any]
    | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter:
    """Create a GenomeSpy ``selection_interval`` parameter.

    Args:
        name: Parameter name. A stable name is generated when omitted.
        clear: A string or object that defines the events that should clear the selection. Set to ``false`` to disable these events. Legend-bound point selections also reset on unmodified background clicks, independently of this property. __Default value:__ ``"dblclick"``; no ``clear`` event for legend-bound point selections.
        encodings: Schema-defined configuration property.
        extent: Visual extent of the interval selection rectangle. ``"auto"`` draws one spanning rectangle when the selected channel can span a concat safely. ``"view"`` draws one rectangle per participating view. ``"container"`` requires one spanning rectangle. __Default value:__ ``"auto"``
        mark: Interval selections display a rectangle mark to show the selected range. Use the ``mark`` property to adjust the appearance of this rectangle.
        on: A string or object that defines the events to which the selection should listen. __Default value:__ - point selections: ``"click"`` - interval selections: - ``"mousedown[event.shiftKey]"`` when any brushed channel is zoomable - ``"mousedown"`` otherwise
        touchDrag: Enables one-finger dragging to draw or move the brush, including on plots that support panning. An expression can read a bound parameter to switch between brushing and panning. With double-click clearing and no clear-event filter, a tap outside the brush also clears it when ``touchDrag`` is explicitly enabled. If ``touchDrag`` is omitted, tap clearing applies when the brushed channels are non-zoomable and ``on`` has no event filter. __Default value:__ ``true`` when ``on`` has no event filter and the plot has no zoomable axis for panning, otherwise ``false``.
        zoom: Controls whether an active interval selection can be resized by mouse wheel. The wheel interaction only applies when the cursor is over the interval. Interval brushes can also be resized by dragging their visible edges. Can be: - ``true`` / ``false`` - event type string such as ``"wheel"`` or ``"wheel[event.altKey]"`` - an ``EventConfig`` object Currently, only ``"wheel"`` events are supported. __Default value:__ - ``false`` when any brushed channel uses a zoomable scale - ``true`` otherwise
        bind: Schema-defined configuration property.
        description: A description of the parameter. Can be used for documentation and to explain the meaning of the control or selection.
        persist: Whether the parameter should be persisted in bookmarks and provenance. This primarily affects GenomeSpy App behavior. Set to ``false`` for ephemeral params (e.g., hover selections) or when the selection cannot be persisted due to missing ``encoding.key``. __Default value:__ ``true``
        push: Reuses the nearest same-named parameter in an ancestor scope and writes updates to it. Declare the target parameter on the ancestor first. This is useful when interaction in a child view updates state owned by a composed view, such as a parameter that controls a shared scale.
        value: Initial value for the selection.
        empty: Whether an empty selection matches as a predicate.

    Returns:
        A reusable parameter handle.

    Raises:
        TypeError: If the generated parameter definition is invalid.

    Example:
        >>> selection_interval().param.to_dict(validate=False)
        {...}
    """
    config = {
        "type": "interval",
        "clear": clear,
        "encodings": encodings,
        "extent": extent,
        "mark": mark,
        "on": on,
        "touchDrag": touchDrag,
        "zoom": zoom,
    }
    from genome_spy._parameters import _make_parameter

    return _make_parameter(
        name,
        select=config,
        bind=bind,
        description=description,
        persist=persist,
        push=push,
        value=value,
        empty=empty,
        _variants=(
            core.PositionalIntervalSelectionParameter,
            core.GradientIntervalSelectionParameterColor,
            core.GradientIntervalSelectionParameterFill,
            core.GradientIntervalSelectionParameterStroke,
        ),
    )


def selection_point(
    name: str | None = None,
    /,
    *,
    clear: DomEventType_T
    | core.EventConfig
    | EventConfigKwds
    | str
    | bool
    | UndefinedType = Undefined,
    encodings: Sequence[
        Literal["x"]
        | Literal["y"]
        | Literal["color"]
        | Literal["fill"]
        | Literal["stroke"]
        | Literal["shape"]
    ]
    | UndefinedType = Undefined,
    on: DomEventType_T
    | core.EventConfig
    | EventConfigKwds
    | str
    | UndefinedType = Undefined,
    toggle: bool | UndefinedType = Undefined,
    bind: Literal["legend"] | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    persist: bool | UndefinedType = Undefined,
    push: Literal["outer"] | UndefinedType = Undefined,
    value: Sequence[dict[str, Any]] | UndefinedType = Undefined,
    empty: bool = True,
) -> Parameter:
    """Create a GenomeSpy ``selection_point`` parameter.

    Args:
        name: Parameter name. A stable name is generated when omitted.
        clear: A string or object that defines the events that should clear the selection. Set to ``false`` to disable these events. Legend-bound point selections also reset on unmodified background clicks, independently of this property. __Default value:__ ``"dblclick"``; no ``clear`` event for legend-bound point selections.
        encodings: Schema-defined configuration property.
        on: A string or object that defines the events to which the selection should listen. __Default value:__ - point selections: ``"click"`` - interval selections: - ``"mousedown[event.shiftKey]"`` when any brushed channel is zoomable - ``"mousedown"`` otherwise
        toggle: Controls whether input events with Shift pressed add or remove selected values. - ``true`` -- values can be added or removed while holding Shift. - ``false`` -- only a single value can be selected at a time. __Default value:__ ``true`` when ``on`` uses ``"click"``, ``false`` otherwise.
        bind: Populate this selection by clicking its categorical symbol legend. Plot input is disabled unless ``select.on`` is explicitly specified. Unmodified background clicks reset all legend-bound selections, independently of ``select.clear``. Default double-click clearing is disabled.
        description: A description of the parameter. Can be used for documentation and to explain the meaning of the control or selection.
        persist: Whether the parameter should be persisted in bookmarks and provenance. This primarily affects GenomeSpy App behavior. Set to ``false`` for ephemeral params (e.g., hover selections) or when the selection cannot be persisted due to missing ``encoding.key``. __Default value:__ ``true``
        push: Reuses the nearest same-named parameter in an ancestor scope and writes updates to it. Declare the target parameter on the ancestor first. This is useful when interaction in a child view updates state owned by a composed view, such as a parameter that controls a shared scale.
        value: Initial raw categories, keyed by the declared encoding channel.
        empty: Whether an empty selection matches as a predicate.

    Returns:
        A reusable parameter handle.

    Raises:
        TypeError: If the generated parameter definition is invalid.

    Example:
        >>> selection_point().param.to_dict(validate=False)
        {...}
    """
    config = {
        "type": "point",
        "clear": clear,
        "encodings": encodings,
        "on": on,
        "toggle": toggle,
    }
    from genome_spy._parameters import _make_parameter

    return _make_parameter(
        name,
        select=config,
        bind=bind,
        description=description,
        persist=persist,
        push=push,
        value=value,
        empty=empty,
        _variants=(
            core.RecordSelectionParameter,
            core.CategorySelectionParameterX,
            core.CategorySelectionParameterY,
            core.CategorySelectionParameterColor,
            core.CategorySelectionParameterFill,
            core.CategorySelectionParameterStroke,
            core.CategorySelectionParameterShape,
        ),
    )


def title(
    text: str | core.ExprRef | dict[str, Any],
    /,
    *,
    align: Align_T | UndefinedType = Undefined,
    anchor: TitleAnchor_T | UndefinedType = Undefined,
    angle: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    baseline: Baseline_T | UndefinedType = Undefined,
    color: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    dx: float | UndefinedType = Undefined,
    dy: float | UndefinedType = Undefined,
    font: str | UndefinedType = Undefined,
    fontSize: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    fontStyle: FontStyle_T | UndefinedType = Undefined,
    fontWeight: FontWeight_T | UndefinedType = Undefined,
    frame: TitleFrame_T | UndefinedType = Undefined,
    offset: float | UndefinedType = Undefined,
    orient: TitleOrient_T | UndefinedType = Undefined,
    reserve: bool | UndefinedType = Undefined,
    style: str | Sequence[str] | UndefinedType = Undefined,
    subtitle: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    subtitleColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    subtitleFont: str | UndefinedType = Undefined,
    subtitleFontSize: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    subtitleFontStyle: FontStyle_T | UndefinedType = Undefined,
    subtitleFontWeight: FontWeight_T | UndefinedType = Undefined,
    subtitlePadding: float | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> core.Title:
    """Create a chart title object.

    Args:
        text (str | ExprRef | dict[str, Any]): The title text.
        align (Align_T): Horizontal text alignment for title text. One of ``"left"``, ``"center"``, or ``"right"``.
        anchor (TitleAnchor_T): The anchor position for placing the title and subtitle text. One of ``"start"``, ``"middle"``, or ``"end"``. For example, with an orientation of top these anchor positions map to a left-, center-, or right-aligned title.
        angle (float | ExprRef | dict[str, Any]): Angle in degrees of title and subtitle text.
        baseline (Baseline_T): Vertical text baseline for title and subtitle text. One of ``"alphabetic"`` (default), ``"top"``, ``"middle"``, or ``"bottom"``.
        color (str | ExprRef | dict[str, Any]): Text color for title text.
        dx (float): Delta offset for title and subtitle text x-coordinate.
        dy (float): Delta offset for title and subtitle text y-coordinate.
        font (str): Font name for title text.
        fontSize (float | ExprRef | dict[str, Any]): Font size in pixels for title text.
        fontStyle (FontStyle_T): Font style for title text.
        fontWeight (FontWeight_T): Font weight for title text. This can be either a string (e.g ``"bold"``, ``"normal"``) or a number (``100``, ``200``, ``300``, ..., ``900`` where ``"normal"`` = ``400`` and ``"bold"`` = ``700``).
        frame (TitleFrame_T): The reference frame for the title anchor. ``"group"`` anchors the title along the plot area. ``"bounds"`` anchors the title along the full bounds, including axes, legends, and other reserved space. __Default value:__ ``"group"``
        offset (float): The orthogonal offset in pixels by which to displace the title group from its position along the edge of the chart.
        orient (TitleOrient_T): Default title orientation (``"none"``, ``"top"``, ``"bottom"``, ``"left"``, or ``"right"``)
        reserve (bool): Whether the title reserves layout space outside the plot area. Reserved titles are placed outside axes, legends, and other guide space on the same side. Setting this to ``false`` lets the title render without affecting layout, enabling wilder layouts where titles may overlap nearby content. __Default value:__ ``true``
        style (str | Sequence[str]): A mark style property to apply to the title text mark. If not specified, a default style of ``"group-title"`` is applied.
        subtitle (str | ExprRef | dict[str, Any]): The subtitle text.
        subtitleColor (str | ExprRef | dict[str, Any]): Text color for subtitle text.
        subtitleFont (str): Font name for subtitle text.
        subtitleFontSize (float | ExprRef | dict[str, Any]): Font size in pixels for subtitle text.
        subtitleFontStyle (FontStyle_T): Font style for subtitle text.
        subtitleFontWeight (FontWeight_T): Font weight for subtitle text. This can be either a string (e.g ``"bold"``, ``"normal"``) or a number (``100``, ``200``, ``300``, ..., ``900`` where ``"normal"`` = ``400`` and ``"bold"`` = ``700``).
        subtitlePadding (float): Padding in pixels between title and subtitle text. __Default value:__ ``3``
        zindex (float): Z-order of the title relative to the view content. Values greater than ``0`` render after the view marks. Values less than or equal to ``0`` render before the marks. __Default value:__ ``1``
    """
    properties = {
        "text": text,
        "align": align,
        "anchor": anchor,
        "angle": angle,
        "baseline": baseline,
        "color": color,
        "dx": dx,
        "dy": dy,
        "font": font,
        "fontSize": fontSize,
        "fontStyle": fontStyle,
        "fontWeight": fontWeight,
        "frame": frame,
        "offset": offset,
        "orient": orient,
        "reserve": reserve,
        "style": style,
        "subtitle": subtitle,
        "subtitleColor": subtitleColor,
        "subtitleFont": subtitleFont,
        "subtitleFontSize": subtitleFontSize,
        "subtitleFontStyle": subtitleFontStyle,
        "subtitleFontWeight": subtitleFontWeight,
        "subtitlePadding": subtitlePadding,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.Title(**defined)


def dynamic_opacity(
    *,
    channel: PrimaryPositionalChannel_T | Literal["auto"] | UndefinedType = Undefined,
    unitsPerPixel: Sequence[float | core.ExprRef | dict[str, Any]]
    | UndefinedType = Undefined,
    values: Sequence[float] | UndefinedType = Undefined,
) -> core.DynamicOpacity:
    """Create a zoom-dependent opacity definition.

    Args:
        channel (PrimaryPositionalChannel_T | Literal['auto']): The positional channel whose scale domain controls the opacity. If set to ``"auto"``, both ``x`` and ``y`` scales may contribute. If omitted, ``x`` is used when available and ``y`` is used as a fallback.
        unitsPerPixel (Sequence[float | ExprRef | dict[str, Any]]): Opacity stops expressed as units (base pairs, for example) per pixel. The values must be positive. Each stop is paired with an opacity in ``values`` at the same index. Stops can be constants or expression references.
        values (Sequence[float]): Opacity values that match the given ``unitsPerPixel`` stops. Values outside the stop range are clamped to the nearest stop.
    """
    properties = {
        "channel": channel,
        "unitsPerPixel": unitsPerPixel,
        "values": values,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.DynamicOpacity(**defined)


def data_format(
    *,
    columns: Sequence[str] | UndefinedType = Undefined,
    delimiter: str | UndefinedType = Undefined,
    parse: core.Parse | ParseKwds | None | UndefinedType = Undefined,
    property: str | UndefinedType = Undefined,
    type: str | UndefinedType = Undefined,
) -> core.DataFormat:
    """Create a data-format wrapper.

    Args:
        columns (Sequence[str]): Optional ordered list of field names for headerless BEDPE input. If omitted, BEDPE fields are resolved from the default BEDPE column order or from a matching header row when present.
        delimiter (str): The delimiter between records. The delimiter must be a single character (i.e., a single 16-bit code unit); so, ASCII delimiters are fine, but emoji delimiters are not.
        parse (Parse | ParseKwds | None): If set to ``null``, disable type inference based on the spec and only use type inference based on the data. Alternatively, a parsing directive object can be provided for explicit data types. Each property of the object corresponds to a field name, and the value to the desired data type (one of ``"number"``, ``"boolean"``, ``"date"``, or null (do not parse the field)). For example, ``"parse": {"modified_on": "date"}`` parses the ``modified_on`` field in each input record a Date value. For ``"date"``, we parse data based using Javascript's ``Date.parse()``. Specific date formats can be provided (e.g., ``{foo: "date:'%m%d%Y'"}``), using the d3-time-format syntax. UTC date format parsing is supported similarly (e.g., ``{foo: "utc:'%m%d%Y'"}``). See more about UTC parsing in the Vega-Lite UTC time documentation.
        property (str): The JSON property containing the desired data. This parameter can be used when the loaded JSON file may have surrounding structure or meta-data. For example ``"property": "values.features"`` is equivalent to retrieving ``json.values.features`` from the loaded JSON object.
        type (str): Type of input data: ``"json"``, ``"csv"``, ``"tsv"``, ``"dsv"``. __Default value:__ The default format type is determined by the extension of the file URL. Compression suffixes such as ``.gz`` are ignored during inference. If no extension is detected, ``"json"`` will be used by default.
    """
    properties = {
        "columns": columns,
        "delimiter": delimiter,
        "parse": parse,
        "property": property,
        "type": type,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.DataFormat(**defined)


def view(
    *,
    fill: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    fillOpacity: float | UndefinedType = Undefined,
    shadowBlur: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowOffsetX: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowOffsetY: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowOpacity: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    stroke: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    strokeOpacity: float | UndefinedType = Undefined,
    strokeWidth: float | UndefinedType = Undefined,
    strokeZindex: float | UndefinedType = Undefined,
    style: str | Sequence[str] | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> core.ViewBackground:
    """Create a view background configuration.

    Args:
        fill (str | ExprRef | dict[str, Any]): Fill color of the view background.
        fillOpacity (float): Opacity of the view background fill.
        shadowBlur (float | ExprRef | dict[str, Any]): The blur radius of the drop shadow in pixels. Higher values produce a more diffuse shadow. **Default value:** ``0``
        shadowColor (str | ExprRef | dict[str, Any]): The color of the drop shadow. Any valid CSS color string is allowed. **Default value:** ``"black"``
        shadowOffsetX (float | ExprRef | dict[str, Any]): The horizontal offset of the drop shadow in pixels. Positive values move the shadow to the right. **Default value:** ``0``
        shadowOffsetY (float | ExprRef | dict[str, Any]): The vertical offset of the drop shadow in pixels. Positive values move the shadow downward. **Default value:** ``0``
        shadowOpacity (float | ExprRef | dict[str, Any]): The opacity of the drop shadow. Value between ``0`` (fully transparent) and ``1`` (fully opaque). **Default value:** ``0`` (disabled)
        stroke (str | ExprRef | dict[str, Any]): Stroke color of the view background.
        strokeOpacity (float): Opacity of the view background stroke.
        strokeWidth (float): Stroke width of the view background border.
        strokeZindex (float): Z-order of the background stroke relative to the view content. Values greater than ``0`` render after the view marks. Values less than or equal to ``0`` render before the marks. __Default value:__ ``0``, or ``10`` when the view content is clipped or scrollable.
        style (str | Sequence[str]): Named style reference(s) resolved from ``config.style``. If an array is provided, later styles override earlier ones. __Default value:__ ``"cell"``
        zindex (float): Z-order of the background fill relative to the view content. Values greater than ``0`` render after the view marks. Values less than or equal to ``0`` render before the marks. __Default value:__ ``0``
    """
    properties = {
        "fill": fill,
        "fillOpacity": fillOpacity,
        "shadowBlur": shadowBlur,
        "shadowColor": shadowColor,
        "shadowOffsetX": shadowOffsetX,
        "shadowOffsetY": shadowOffsetY,
        "shadowOpacity": shadowOpacity,
        "stroke": stroke,
        "strokeOpacity": strokeOpacity,
        "strokeWidth": strokeWidth,
        "strokeZindex": strokeZindex,
        "style": style,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.ViewBackground(**defined)


def view_config(
    *,
    continuousHeight: float | UndefinedType = Undefined,
    continuousWidth: float | UndefinedType = Undefined,
    discreteHeight: float | core.Step | StepKwds | UndefinedType = Undefined,
    discreteWidth: float | core.Step | StepKwds | UndefinedType = Undefined,
    fill: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    fillOpacity: float | UndefinedType = Undefined,
    shadowBlur: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowColor: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowOffsetX: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowOffsetY: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    shadowOpacity: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    step: float | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    stroke: str | core.ExprRef | dict[str, Any] | UndefinedType = Undefined,
    strokeOpacity: float | UndefinedType = Undefined,
    strokeWidth: float | UndefinedType = Undefined,
    strokeZindex: float | UndefinedType = Undefined,
    zindex: float | UndefinedType = Undefined,
) -> core.ViewConfig:
    """Create a top-level view config object.

    Args:
        continuousHeight (float): The default height when the view has a continuous y scale. __Default value:__ ``"container"``
        continuousWidth (float): The default width when the view has a continuous x scale. __Default value:__ ``"container"``
        discreteHeight (float | Step | StepKwds): The default height when the view has a discrete y scale or no y scale. This may be a fixed height or a step size for each discrete domain value. __Default value:__ ``"container"``
        discreteWidth (float | Step | StepKwds): The default width when the view has a discrete x scale or no x scale. This may be a fixed width or a step size for each discrete domain value. __Default value:__ ``"container"``
        fill (str | ExprRef | dict[str, Any]): Fill color of the view background.
        fillOpacity (float): Opacity of the view background fill.
        shadowBlur (float | ExprRef | dict[str, Any]): The blur radius of the drop shadow in pixels. Higher values produce a more diffuse shadow. **Default value:** ``0``
        shadowColor (str | ExprRef | dict[str, Any]): The color of the drop shadow. Any valid CSS color string is allowed. **Default value:** ``"black"``
        shadowOffsetX (float | ExprRef | dict[str, Any]): The horizontal offset of the drop shadow in pixels. Positive values move the shadow to the right. **Default value:** ``0``
        shadowOffsetY (float | ExprRef | dict[str, Any]): The vertical offset of the drop shadow in pixels. Positive values move the shadow downward. **Default value:** ``0``
        shadowOpacity (float | ExprRef | dict[str, Any]): The opacity of the drop shadow. Value between ``0`` (fully transparent) and ``1`` (fully opaque). **Default value:** ``0`` (disabled)
        step (float | ExprRef | dict[str, Any]): Default step size for discrete view sizes. __Default value:__ none
        stroke (str | ExprRef | dict[str, Any]): Stroke color of the view background.
        strokeOpacity (float): Opacity of the view background stroke.
        strokeWidth (float): Stroke width of the view background border.
        strokeZindex (float): Z-order of the stroke relative to the view content. Values greater than ``0`` render the stroke after the view marks. Values less than or equal to ``0`` render before the marks. The default value depends on the element type.
        zindex (float): Z-order relative to the view content. Values greater than ``0`` render after the view marks. Values less than or equal to ``0`` render before the marks. The default value depends on the element type.
    """
    properties = {
        "continuousHeight": continuousHeight,
        "continuousWidth": continuousWidth,
        "discreteHeight": discreteHeight,
        "discreteWidth": discreteWidth,
        "fill": fill,
        "fillOpacity": fillOpacity,
        "shadowBlur": shadowBlur,
        "shadowColor": shadowColor,
        "shadowOffsetX": shadowOffsetX,
        "shadowOffsetY": shadowOffsetY,
        "shadowOpacity": shadowOpacity,
        "step": step,
        "stroke": stroke,
        "strokeOpacity": strokeOpacity,
        "strokeWidth": strokeWidth,
        "strokeZindex": strokeZindex,
        "zindex": zindex,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.ViewConfig(**defined)


def config(
    *,
    arrow: core.ArrowConfig | dict[str, Any] | UndefinedType = Undefined,
    axis: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisBottom: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisIndex: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisLeft: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisLocus: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisNominal: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisOrdinal: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisQuantitative: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisRight: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisTop: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisX: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    axisY: core.AxisConfig | AxisConfigKwds | UndefinedType = Undefined,
    header: core.FacetHeader | dict[str, Any] | UndefinedType = Undefined,
    headerColumn: core.FacetHeader | dict[str, Any] | UndefinedType = Undefined,
    headerRow: core.FacetHeader | dict[str, Any] | UndefinedType = Undefined,
    legend: core.LegendConfig | LegendConfigKwds | UndefinedType = Undefined,
    legendTrack: core.LegendConfig | LegendConfigKwds | UndefinedType = Undefined,
    link: core.LinkConfig | LinkConfigKwds | UndefinedType = Undefined,
    mark: core.MarkConfig | MarkConfigKwds | UndefinedType = Undefined,
    point: core.PointConfig | PointConfigKwds | UndefinedType = Undefined,
    range: core.RangeConfig | RangeConfigKwds | UndefinedType = Undefined,
    raster: dict[str, Any] | UndefinedType = Undefined,
    rect: core.RectConfig | RectConfigKwds | UndefinedType = Undefined,
    rule: core.RuleConfig | RuleConfigKwds | UndefinedType = Undefined,
    scale: core.ScaleConfig | ScaleConfigKwds | UndefinedType = Undefined,
    style: dict[str, Any] | UndefinedType = Undefined,
    text: core.TextConfig | TextConfigKwds | UndefinedType = Undefined,
    tick: core.TickConfig | dict[str, Any] | UndefinedType = Undefined,
    title: core.TitleConfig | TitleConfigKwds | UndefinedType = Undefined,
    view: core.ViewConfig | ViewConfigKwds | UndefinedType = Undefined,
) -> core.GenomeSpyConfig:
    """Create a top-level GenomeSpy config object.

    Args:
        arrow (ArrowConfig | dict[str, Any]): Defaults for arrow marks.
        axis (AxisConfig | AxisConfigKwds): Defaults shared by all axes.
        axisBottom (AxisConfig | AxisConfigKwds): Defaults for bottom-oriented axes.
        axisIndex (AxisConfig | AxisConfigKwds): Defaults for axes that visualize GenomeSpy ``index`` scales.
        axisLeft (AxisConfig | AxisConfigKwds): Defaults for left-oriented axes.
        axisLocus (AxisConfig | AxisConfigKwds): Defaults for axes that visualize GenomeSpy ``locus`` scales.
        axisNominal (AxisConfig | AxisConfigKwds): Defaults for axes that visualize nominal data.
        axisOrdinal (AxisConfig | AxisConfigKwds): Defaults for axes that visualize ordinal data.
        axisQuantitative (AxisConfig | AxisConfigKwds): Defaults for axes that visualize quantitative data.
        axisRight (AxisConfig | AxisConfigKwds): Defaults for right-oriented axes.
        axisTop (AxisConfig | AxisConfigKwds): Defaults for top-oriented axes.
        axisX (AxisConfig | AxisConfigKwds): Defaults for x axes.
        axisY (AxisConfig | AxisConfigKwds): Defaults for y axes.
        header (FacetHeader | dict[str, Any]): Defaults for facet category labels, using view-title property names.
        headerColumn (FacetHeader | dict[str, Any]): Defaults for column facet labels, overriding general header defaults.
        headerRow (FacetHeader | dict[str, Any]): Defaults for row facet labels, overriding general header defaults.
        legend (LegendConfig | LegendConfigKwds): Defaults shared by all legends. Set ``disable`` to ``true`` to suppress automatic legend creation by default.
        legendTrack (LegendConfig | LegendConfigKwds): Defaults for legends of track-like views that use ``index`` or ``locus`` scales on the x channel. __Default value:__ ``{ "style": "track-bottom-legend" }``
        link (LinkConfig | LinkConfigKwds): Defaults for link marks.
        mark (MarkConfig | MarkConfigKwds): Defaults shared by all mark types.
        point (PointConfig | PointConfigKwds): Defaults for point marks.
        range (RangeConfig | RangeConfigKwds): Named reusable ranges for channels such as ``shape``, ``size``, and color.
        raster (dict[str, Any]): Defaults for raster marks.
        rect (RectConfig | RectConfigKwds): Defaults for rect marks.
        rule (RuleConfig | RuleConfigKwds): Defaults for rule marks.
        scale (ScaleConfig | ScaleConfigKwds): Defaults for scale behavior and scale-type-specific buckets.
        style (dict[str, Any]): Named reusable style buckets that marks, axes, legends, titles, and views can reference through their ``style`` properties.
        text (TextConfig | TextConfigKwds): Defaults for text marks.
        tick (TickConfig | dict[str, Any]): Defaults for tick marks.
        title (TitleConfig | TitleConfigKwds): Defaults for view titles.
        view (ViewConfig | ViewConfigKwds): Defaults for view background styling, including fill, stroke, shadow, and z-order properties.
    """
    properties = {
        "arrow": arrow,
        "axis": axis,
        "axisBottom": axisBottom,
        "axisIndex": axisIndex,
        "axisLeft": axisLeft,
        "axisLocus": axisLocus,
        "axisNominal": axisNominal,
        "axisOrdinal": axisOrdinal,
        "axisQuantitative": axisQuantitative,
        "axisRight": axisRight,
        "axisTop": axisTop,
        "axisX": axisX,
        "axisY": axisY,
        "header": header,
        "headerColumn": headerColumn,
        "headerRow": headerRow,
        "legend": legend,
        "legendTrack": legendTrack,
        "link": link,
        "mark": mark,
        "point": point,
        "range": range,
        "raster": raster,
        "rect": rect,
        "rule": rule,
        "scale": scale,
        "style": style,
        "text": text,
        "tick": tick,
        "title": title,
        "view": view,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    if isinstance(defined.get("view"), core.ViewBackground):
        defined["view"] = core.ViewConfig(**defined["view"].to_dict(validate=False))
    return core.GenomeSpyConfig(**defined)


def binding(
    *,
    autocomplete: str | UndefinedType = Undefined,
    debounce: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    input: Literal["text", "number", "color"] | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    placeholder: str | UndefinedType = Undefined,
) -> core.BindInput:
    """Create a generic input binding.

    Args:
        autocomplete (str): A hint for form autofill. See the HTML autocomplete attribute for additional information.
        debounce (float): If defined, delays event handling until the specified milliseconds have elapsed since the last event was fired.
        description (str): An optional description or help text that is shown below the input element.
        input (Literal['text', 'number', 'color']): The type of input element to use. The valid values are ``"checkbox"``, ``"radio"``, ``"range"``, ``"select"``, ``"text"``, ``"number"``, and ``"color"``.
        name (str): By default, the parameter name is used to label input elements. This ``name`` property can be used instead to specify a custom label for the bound parameter.
        placeholder (str): Text that appears in the form control when it has no value set.
    """
    properties = {
        "autocomplete": autocomplete,
        "debounce": debounce,
        "description": description,
        "input": input,
        "name": name,
        "placeholder": placeholder,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.BindInput(**defined)


def binding_checkbox(
    *,
    debounce: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
) -> core.BindCheckbox:
    """Create a checkbox input binding.

    Args:
        debounce (float): If defined, delays event handling until the specified milliseconds have elapsed since the last event was fired.
        description (str): An optional description or help text that is shown below the input element.
        name (str): By default, the parameter name is used to label input elements. This ``name`` property can be used instead to specify a custom label for the bound parameter.
    """
    properties = {
        "input": "checkbox",
        "debounce": debounce,
        "description": description,
        "name": name,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.BindCheckbox(**defined)


def binding_radio(
    *,
    debounce: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    labels: Sequence[str] | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    options: Sequence[Any] | UndefinedType = Undefined,
) -> core.BindRadioSelect:
    """Create a radio input binding.

    Args:
        debounce (float): If defined, delays event handling until the specified milliseconds have elapsed since the last event was fired.
        description (str): An optional description or help text that is shown below the input element.
        labels (Sequence[str]): An array of label strings to represent the ``options`` values. If unspecified, the ``options`` value will be coerced to a string and used as the label.
        name (str): By default, the parameter name is used to label input elements. This ``name`` property can be used instead to specify a custom label for the bound parameter.
        options (Sequence[Any]): An array of options to select from.
    """
    properties = {
        "input": "radio",
        "debounce": debounce,
        "description": description,
        "labels": labels,
        "name": name,
        "options": options,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.BindRadioSelect(**defined)


def binding_range(
    *,
    debounce: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    max: float | UndefinedType = Undefined,
    min: float | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    step: float | UndefinedType = Undefined,
) -> core.BindRange:
    """Create a range input binding.

    Args:
        debounce (float): If defined, delays event handling until the specified milliseconds have elapsed since the last event was fired.
        description (str): An optional description or help text that is shown below the input element.
        max (float): Sets the maximum slider value. Defaults to the larger of the signal value and ``100``.
        min (float): Sets the minimum slider value. Defaults to the smaller of the signal value and ``0``.
        name (str): By default, the parameter name is used to label input elements. This ``name`` property can be used instead to specify a custom label for the bound parameter.
        step (float): Sets the minimum slider increment. If undefined, the step size will be automatically determined based on the ``min`` and ``max`` values.
    """
    properties = {
        "input": "range",
        "debounce": debounce,
        "description": description,
        "max": max,
        "min": min,
        "name": name,
        "step": step,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.BindRange(**defined)


def binding_select(
    *,
    debounce: float | UndefinedType = Undefined,
    description: str | UndefinedType = Undefined,
    labels: Sequence[str] | UndefinedType = Undefined,
    name: str | UndefinedType = Undefined,
    options: Sequence[Any] | UndefinedType = Undefined,
) -> core.BindRadioSelect:
    """Create a select input binding.

    Args:
        debounce (float): If defined, delays event handling until the specified milliseconds have elapsed since the last event was fired.
        description (str): An optional description or help text that is shown below the input element.
        labels (Sequence[str]): An array of label strings to represent the ``options`` values. If unspecified, the ``options`` value will be coerced to a string and used as the label.
        name (str): By default, the parameter name is used to label input elements. This ``name`` property can be used instead to specify a custom label for the bound parameter.
        options (Sequence[Any]): An array of options to select from.
    """
    properties = {
        "input": "select",
        "debounce": debounce,
        "description": description,
        "labels": labels,
        "name": name,
        "options": options,
    }
    defined: dict[str, Any] = {
        key: value for key, value in properties.items() if value is not Undefined
    }
    return core.BindRadioSelect(**defined)


__all__ = [
    "Locus",
    "locus",
    "compare",
    "datum",
    "value",
    "title",
    "dynamic_opacity",
    "data_format",
    "view",
    "view_config",
    "config",
    "binding",
    "binding_checkbox",
    "binding_radio",
    "binding_range",
    "binding_select",
    "param",
    "ruler",
    "selection_interval",
    "selection_point",
    "DatumChannelMethodMixin",
    "LocusChannelMethodMixin",
    "ValueChannelMethodMixin",
]
