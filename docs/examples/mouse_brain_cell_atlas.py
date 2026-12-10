"""Mouse Brain Cell Atlas with MERFISH.

Brush an expression UMAP or tissue map to explore the same 120,065 cells
in a section of adult mouse brain.
"""

import genome_spy as gs

META = {
    "category": "Single-cell expression",
    "height": 730,
    "max_width": 1140,
    "intrinsic_height": True,
}

cells = gs.Data(
    url="https://data.genomespy.app/datasets/allen-dentate-gyrus-merfish/v9/whole-section-cells.arrow.gz",
    format=gs.data_format(type="arrow"),
)
expression_brush = gs.param("expressionBrush")
tissue_brush = gs.param("tissueBrush")
hovered_subclass = gs.param("hoveredSubclass", persist=False)
cell_group = gs.selection_point(
    "selectedCellGroup", encodings=["color"], toggle=True, bind="legend"
)

# Each scatterplot can test the fields projected by the other view's brush.
highlighted = gs.SelectionPredicateDefinition(
    and_=[
        gs.ParameterPredicate(param=cell_group.name),
        gs.ParameterPredicate(param=expression_brush.name, project="source"),
        gs.ParameterPredicate(param=tissue_brush.name, project="source"),
        gs.ParameterPredicate(
            param=hovered_subclass.name,
            project={"x": gs.SelectionFieldTarget(field="subclass")},
        ),
    ]
)
is_highlighted = gs.when(gs.NamedSelectionPredicateRef(ref="highlighted"))
scatter = (
    gs.Chart()
    .mark_point(size=gs.expr("min(42, width * height / (300 * 300) * zoomLevel())"))
    .properties(
        width="container", aspectRatio=1, predicates={"highlighted": highlighted}
    )
)
expression = (
    scatter.properties(name="expression", title="Expression UMAP")
    .encode(
        x=gs.X("umapX:Q")
        .axis(title="UMAP 1")
        .scale(domain=[-11, 16], nice=False, zoom=True),
        y=gs.Y("umapY:Q")
        .axis(title="UMAP 2")
        .scale(domain=[-12, 13], nice=False, zoom=True),
    )
    .add_params(
        gs.selection_interval(expression_brush.name, push="outer", encodings=["x", "y"])
    )
)
section = (
    scatter.properties(name="tissue", title="Section 38")
    .encode(
        x=gs.X("spatialX:Q")
        .axis(title="Section x (mm)")
        .scale(domain=[0, 11], nice=False, zoom=True),
        y=gs.Y("spatialY:Q")
        .axis(title="Section y (mm)")
        .scale(domain=[0, 11], nice=False, reverse=True, zoom=True),
    )
    .add_params(
        gs.selection_interval(tissue_brush.name, push="outer", encodings=["x", "y"])
    )
)
scatterplots = (
    (expression | section)
    .properties(
        spacing=12,
        legends={
            "color": gs.Legend(
                title="Broad cell group",
                titleOrient="left",
                orient="top",
                direction="horizontal",
                columns=3,
                labelLimit=160,
                symbolOpacity=1,
                offset=8,
            )
        },
    )
    .resolve_scale(y="independent", color="shared")
    .resolve_legend(color="shared")
    .transform_identifier()
    .encode(
        color=is_highlighted.then(gs.Color("cellGroup:N")).otherwise(
            gs.value("#e1e7ea")
        ),
        order=is_highlighted.then(gs.value(1)).otherwise(gs.value(0)),
        tooltip=[
            gs.Tooltip(field="cellGroup", title="Broad cell group"),
            gs.Tooltip(field="region", title="CCF region"),
            gs.Tooltip(field="atlasClass", title="Atlas class"),
            gs.Tooltip(field="subclass", title="Atlas subclass"),
            gs.Tooltip(field="supertype", title="Atlas supertype"),
            gs.Tooltip(field="cluster", title="Atlas cluster"),
            gs.Tooltip(field="mappingScore", title="Mapping score", format=".2f"),
            gs.Tooltip(field="cellId", title="Cell ID"),
        ],
    )
)

subclasses = (
    gs.Chart(gs.NamedData(name="selectedCells"))
    .properties(
        name="subclassCounts",
        title=gs.Title(
            text=gs.expr(
                "selectionActive(expressionBrush) || selectionActive(tissueBrush) "
                "|| selectionActive(selectedCellGroup) "
                "? 'Top subclasses in selection' : 'Top subclasses'"
            ),
            anchor="start",
            subtitle="Hover to highlight cells",
        ),
        height=155,
    )
    .add_params(
        gs.selection_point(
            hovered_subclass.name, push="outer", encodings=["x"], on="mouseover"
        )
    )
    .transform_aggregate(groupby=["subclass", "cellGroup"])
    .transform_joinaggregate(ops=["sum"], fields=["count"], as_=["total"])
    .transform_calculate(fraction=gs.datum.count / gs.datum.total)
    .transform_window(
        sort=gs.CompareParams(
            field=["count", "subclass"], order=["descending", "ascending"]
        ),
        ops=["row_number"],
        as_=["rank"],
    )
    .transform_filter(gs.datum.rank <= 10)
    .transform_collect(sort=gs.CompareParams(field="rank"))
    .transform_values(field="subclass", param="subclassOrder")
    .transform_values(field="count", param="shownCounts")
    .mark_rect()
    .encode(
        x=gs.X("subclass:N")
        .axis(title=None)
        .scale(type="band", domain=gs.expr("subclassOrder"), padding=0.2),
        y=gs.Y("count:Q")
        .axis(title="Cells", format="~s", tickMinStep=1)
        .scale(
            domain=gs.expr("[0, length(shownCounts) ? shownCounts[0] : 1]"), nice=False
        ),
        y2=gs.datum(0),
        color=gs.Color("cellGroup:N").legend(None),
        opacity=gs.Opacity(
            gs.value(0.3), condition={"param": hovered_subclass.name, "value": 1}
        ),
        tooltip=[
            gs.Tooltip(field="subclass", title="Atlas subclass"),
            gs.Tooltip(field="cellGroup", title="Broad cell group"),
            gs.Tooltip(field="count", title="Cells", format=",d"),
            gs.Tooltip(field="fraction", title="Share of shown cells", format=".1%"),
        ],
    )
)

cohorts = ["Selected", "All cells"]
regions = (
    gs.Chart()
    .properties(
        name="regionComparison",
        title=gs.Title(
            text=gs.expr(
                "length(regionSelectionTotals) && regionSelectionTotals[0] === 0 "
                "? 'No cells selected' : 'Anatomical regions'"
            ),
            anchor="start",
        ),
        height=155,
    )
    .transform_aggregate(
        groupby=["region"], fields=["region"], ops=["count"], as_=["sectionCount"]
    )
    .transform_lookup(
        from_=gs.NamedData(name="selectedRegionCounts"),
        key="region",
        values=["selectedCount"],
        default=0,
    )
    .transform_joinaggregate(
        ops=["sum", "sum"],
        fields=["selectedCount", "sectionCount"],
        as_=["selectedTotal", "sectionTotal"],
    )
    .transform_collect(
        sort=gs.CompareParams(
            field=["sectionCount", "region"], order=["descending", "ascending"]
        )
    )
    .transform_values(field="selectedTotal", param="regionSelectionTotals")
    .transform_calculate(
        cohort="['Selected', 'All cells']",
        share="[datum.selectedTotal ? datum.selectedCount / datum.selectedTotal : 0, "
        "datum.sectionCount / datum.sectionTotal]",
    )
    .transform_flatten(fields=["cohort", "share"])
    .transform_filter("datum.selectedTotal > 0 || datum.cohort === 'All cells'")
    .mark_rect()
    .encode(
        x=gs.X("region:N").axis(title=None).scale(type="band", padding=0.19),
        xOffset=gs.XOffset("cohort:N").scale(
            type="band", domain=cohorts, paddingInner=0.16
        ),
        y=gs.Y("share:Q")
        .axis(title="Share of cells", format=".0%", values=[0, 0.25, 0.5, 0.75, 1])
        .scale(domain=[0, 1], nice=False),
        y2=gs.datum(0),
        fill=gs.Fill("cohort:N")
        .scale(domain=cohorts, range=["#176781", "#cbd3db"])
        .legend(title=None, orient="top", direction="horizontal", columns=2, offset=5),
        tooltip=[
            gs.Tooltip(field="region", title="CCF region"),
            gs.Tooltip(field="cohort", title="Group"),
            gs.Tooltip(field="share", title="Share of cells", format=".1%"),
            gs.Tooltip(
                field="selectedCount", title="Selected cells in region", format=",d"
            ),
            gs.Tooltip(field="selectedTotal", title="All selected cells", format=",d"),
            gs.Tooltip(
                field="sectionCount", title="Section cells in region", format=",d"
            ),
            gs.Tooltip(field="sectionTotal", title="All section cells", format=",d"),
        ],
    )
)

# Publish the filtered cells once while preserving the full input for the baseline.
summaries = (
    (subclasses | regions)
    .properties(spacing=12)
    .resolve_scale(y="independent", color="shared")
    .transform_branch(
        transform=[
            gs.SelectionFilterParams(
                type="filter",
                param=expression_brush.name,
                fields={"x": "umapX", "y": "umapY"},
            ),
            gs.SelectionFilterParams(
                type="filter",
                param=tissue_brush.name,
                fields={"x": "spatialX", "y": "spatialY"},
            ),
            gs.SelectionFilterParams(
                type="filter", param=cell_group.name, fields={"color": "cellGroup"}
            ),
            gs.BranchParams(
                type="branch",
                transform=[
                    gs.AggregateParams(
                        type="aggregate",
                        groupby=["region"],
                        fields=["region"],
                        ops=["count"],
                        as_=["selectedCount"],
                    ),
                    gs.PublishParams(type="publish", dataset="selectedRegionCounts"),
                ],
            ),
            gs.PublishParams(type="publish", dataset="selectedCells"),
        ]
    )
)

chart = (
    (scatterplots & summaries)
    .properties(
        data=cells,
        padding=10,
        spacing=16,
        title=gs.Title(
            text="120,065 cells in a mouse brain section (Yao et al., 2023)",
            anchor="start",
            frame="bounds",
            fontSize=18,
            subtitle="Click legend entries to select groups. Shift-drag to brush. Double-click to clear a brush.",
        ),
    )
    .add_params(expression_brush, tissue_brush, hovered_subclass, cell_group)
    .resolve_scale(x="independent", color="shared")
    .resolve_legend(color="independent")
    .configure(
        axis=gs.AxisConfig(grid=True, gridColor="#e9edf0", tickCount=5),
        axisNominal=gs.AxisConfig(
            grid=False,
            labelAngle=-25,
            labelAlign="right",
            labelBaseline="middle",
            labelLimit=132,
        ),
        point=gs.PointConfig(filled=True, clip=True, opacity=0.4),
    )
)
