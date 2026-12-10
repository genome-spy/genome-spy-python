"""ChromHMM and Epilogos at Gata4.

Compare chromatin states around Gata4 in 66 mouse tissue and developmental-stage
profiles, and see which states are enriched relative to their genome-wide frequency.
"""

import genome_spy as gs

META = {
    "category": "Multi-track genome browsers",
    "height": 480,
    "max_width": 1140,
}

DATA_URL = "https://data.genomespy.app/datasets/encode-mouse-fetal-chromhmm-mm10/v3/"
STATE_COLORS = {
    "Pr-A": "#006d2c",
    "Pr-W": "#b3dba7",
    "Pr-B": "#b2b2bb",
    "Pr-F": "#49a65d",
    "En-Sd": "#eeb800",
    "En-Sp": "#ffe66a",
    "En-W": "#f6efbc",
    "En-Pd": "#796688",
    "En-Pp": "#b4a1bf",
    "Tr-S": "#08519c",
    "Tr-P": "#d2e3ef",
    "Tr-I": "#479dd1",
    "Hc-P": "#eb8b8d",
    "Hc-H": "#ffe2e2",
    "NS": "#f8f8f8",
}
position = gs.Locus("chrom", "chromStart")
end = gs.SecondaryChromPosDef(chrom="chrom", pos="chromEnd")

# The browser pools genome-wide bases separately from the visible BigBed window.
background = gs.Data(
    url=DATA_URL + "state-coverage.tsv",
    format=gs.data_format(parse={"coveredBases": "number"}),
)
max_span = gs.param("maxSpan", value=1_000_000)
track_opacity = gs.param("trackOpacity", expr="span(domain('x')) <= maxSpan ? 1 : 0")
intervals = gs.Data(
    lazy=gs.BigBedData(
        type="bigbed", url=DATA_URL + "chromatin-states.bb", windowSize=max_span
    )
)

epilogos = (
    gs.Chart()
    .transform_categorical_coverage(
        chrom="chrom",
        start="chromStart",
        end="chromEnd",
        category="name",
        as_=["state", "count", "total"],
    )
    .transform_lookup(from_=gs.NamedData(name="background"), key="state", values=["q"])
    .transform_calculate(p=gs.datum.count / gs.datum.total)
    .transform_calculate(s1="datum.p * log(datum.p / datum.q) / LN2")
    .transform_stack(field="s1", offset="diverging", groupby=["chrom", "chromStart"])
    .mark_rect()
    .encode(
        x2=end,
        y=gs.Y("y0:Q")
        .scale(zero=True, domain={"source": "viewport"})
        .axis(title="Bits", grid=True, tickCount=4, gridColor="#e8e8e8"),
        y2=gs.Y2("y1"),
        color=gs.Color("state:N").legend(None),
        tooltip=[
            gs.Tooltip(field="state", title="State code"),
            gs.Tooltip(field="count", title="Profiles in state"),
            gs.Tooltip(field="p", title="Local frequency", format=".0%"),
            gs.Tooltip(field="q", title="Genome-wide frequency", format=".2%"),
            gs.Tooltip(field="s1", title="Contribution (bits)", format="+.2f"),
        ],
    )
    .properties(
        title=gs.Title(text="Pooled Epilogos S1", orient="left"),
        height=100,
        opacity=track_opacity,
    )
)

# One row per sample, with spacing at changes of tissue.
profiles = (
    gs.Chart()
    .add_params(
        gs.param(
            "tissueNames",
            value={"Facial": "Facial prominence", "Neural": "Neural tube"},
        )
    )
    .transform_calculate(tissue="replace(datum.sample, /(E1[1-6]|P0)$/, '')")
    .transform_calculate(
        stage="replace(slice(datum.sample, length(datum.tissue)), /^E1[1-6]$/, '$&.5')"
    )
    .transform_calculate(
        displayName="(tissueNames[datum.tissue] || datum.tissue) + ' ' + datum.stage"
    )
    .transform_branch(
        transform=[
            gs.AggregateParams(
                type="aggregate", groupby=["sample", "tissue", "displayName"]
            ),
            gs.CollectParams(
                type="collect", sort=gs.CompareParams(field=["tissue", "sample"])
            ),
            gs.ValuesParams(type="values", field="displayName", param="profileOrder"),
            gs.WindowParams(
                type="window", ops=["lag"], fields=["tissue"], as_=["previousTissue"]
            ),
            gs.ExprFilterParams(
                type="filter",
                expr="datum.previousTissue != null && datum.tissue !== datum.previousTissue",
            ),
            gs.ValuesParams(
                type="values", field="displayName", param="tissueBoundaries"
            ),
        ]
    )
    .mark_rect()
    .encode(
        x2=end,
        y=gs.Y("displayName:N")
        .scale(
            type="band",
            domain=gs.expr("profileOrder"),
            padding=0.1,
            gapPositions=gs.expr("tissueBoundaries"),
            gapWidth=5,
        )
        .axis(title=None, ticks=False, domain=False, labelFontSize=9),
        color=gs.Color("name:N").legend(
            title="Chromatin state",
            orient="bottom",
            columns=5,
            symbolStrokeColor="#7b8390",
            symbolStrokeWidth=0.5,
        ),
        tooltip=[
            gs.Tooltip(field="displayName", title="Tissue and stage"),
            gs.Tooltip(field="name", title="State code"),
        ],
    )
    .properties(
        title=gs.Title(text="ChromHMM profiles", orient="left"),
        height=gs.Step(step=10),
        viewportHeight="container",
        opacity=track_opacity,
    )
)

gata4_start = gs.UnitSpec(
    data=gs.Data(
        values=[
            {
                "chrom": "chr14",
                "chromStart": 63_271_691,
                "feature": "Annotated Gata4-204 transcription start site",
            }
        ]
    ),
    mark=gs.RuleProps(
        type="rule",
        size=1.5,
        fill="#293445",
        stroke="#fff",
        strokeWidth=0.75,
        strokeDash=[3, 2],
    ),
    encoding=gs.Encoding(
        x=position,
        y=gs.value(0),
        y2=gs.value(1),
        tooltip=[gs.Tooltip(field="feature", title="Landmark")],
    ),
    opacity=track_opacity,
)

tracks = (
    (epilogos & profiles)
    .properties(
        data=intervals,
        spacing=13,
        scales=gs.scales(
            x=gs.Scale(
                name="genome",
                domain=[
                    gs.ChromosomalLocus(chrom="chr14", pos=63_181_234),
                    gs.ChromosomalLocus(chrom="chr14", pos=63_288_624),
                ],
            ),
            color=gs.Scale(
                domain=list(STATE_COLORS), range=list(STATE_COLORS.values())
            ),
        ),
    )
    .add_params(max_span, track_opacity)
    .annotate([gata4_start])
    .encode(
        x=gs.Locus("chrom", "chromStart", axis=gs.GenomeAxis(title="mm10 position"))
    )
    .resolve_scale(x="shared", color="shared")
    .resolve_axis(x="shared")
)

chart = (
    gs.vconcat(tracks, assembly="mm10", data=background)
    .transform_aggregate(
        groupby=["state"], fields=["coveredBases"], ops=["sum"], as_=["coveredBases"]
    )
    .transform_joinaggregate(fields=["coveredBases"], ops=["sum"], as_=["totalBases"])
    .transform_calculate(q=gs.datum.coveredBases / gs.datum.totalBases)
    .transform_publish(dataset="background")
)
