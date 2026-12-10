"""SELL promoter–enhancer contact.

Inspect the SELL chromatin loop on a triangular Hi-C map aligned with histone
signals and neighboring genes in GM12878 cells.
"""

import genome_spy as gs

META = {
    "category": "Multi-track genome browsers",
    "height": 480,
    "max_width": 1140,
}

CONTACTS = [
    {"left": 169_445_000, "right": 169_515_000, "label": "SLC19A2-F5"},
    {"left": 169_572_500, "right": 169_677_500, "label": "SELL"},
    {"left": 169_565_000, "right": 169_775_000, "label": "SELP-FIRRM"},
]
GENES = [
    {"gene": "SLC19A2", "start": 169_433_146, "end": 169_455_182},
    {"gene": "F5", "start": 169_481_188, "end": 169_555_719},
    {"gene": "SELP", "start": 169_558_086, "end": 169_599_362},
    {"gene": "SELL", "start": 169_659_807, "end": 169_680_761},
    {"gene": "SELE", "start": 169_691_780, "end": 169_703_220},
    {"gene": "FIRRM", "start": 169_764_180, "end": 169_823_221},
]
HISTONE_URL = (
    "https://hgdownload.soe.ucsc.edu/goldenPath/hg19/encodeDCC/wgEncodeBroadHistone/"
)
HIC_URL = (
    "https://data.genomespy.app/datasets/geo-gm12878-dpnii-hic/v1/gm12878-dpnii-cis.hic"
)
LINE_COLOR = "#334155"
ANNOTATION_STYLE = "annotation-tooltip"

palette = gs.param(
    "palette",
    value="juiceboxred",
    bind=gs.binding_select(
        name="Color scheme",
        options=["higlassfall", "juiceboxred"],
        labels=["HiGlass Fall", "Juicebox"],
    ),
)
hover = gs.param("contactHover", persist=False)
selected = gs.param("contactSelection", persist=False)
contact_events = (
    gs.selection_point(
        hover.name, push="outer", persist=False, on="pointerover", clear="mouseout"
    ),
    gs.selection_point(
        selected.name, push="outer", persist=False, on="click", toggle=False
    ),
)

matrix = (
    gs.Chart()
    .mark_raster()
    .properties(name="contactMatrix")
    .encode(
        x=gs.RasterDimensionDef(dimension="column", type="locus"),
        y=gs.RasterDimensionDef(dimension="row", type="locus"),
        color=gs.Color("value:Q")
        .title("KR contacts")
        .scale(type="log", scheme=palette, clamp=True)
        .legend(style=None, orient="right"),
    )
)

label_font_size = gs.param("labelFontSize", value=11)
label_line_height = gs.param("labelLineHeight", expr=1.2 * label_font_size)
label_padding = gs.param("labelPadding", value=3)
label_inset = gs.param("labelInset", value=4)
bin_background = (
    gs.Chart()
    .properties(name="binSizeBackground")
    .mark_rect(
        fill="white",
        fillOpacity=0.7,
        x2=1,
        y2=0,
        x2Offset=gs.expr(-label_inset),
        yOffset=gs.expr(-label_inset - 2 * label_padding - label_line_height),
        y2Offset=gs.expr(-label_inset),
    )
    .encode(
        xOffset=gs.XOffset(
            expr="-labelInset - 2 * labelPadding - datum.labelWidth", scale=None
        )
    )
)
bin_label = (
    gs.Chart()
    .properties(name="binSizeLabel")
    .mark_text(
        align="right",
        baseline="middle",
        size=label_font_size,
        xOffset=gs.expr(-label_inset - label_padding),
        yOffset=gs.expr(-label_inset - label_padding - label_line_height / 2),
    )
    .encode(text=gs.Text("resolutionLabel"))
)
# Keep the bin-size label in screen coordinates above the projected raster.
resolution = (
    (bin_background + bin_label)
    .properties(name="binSizeOverlay", projection=None)
    .add_params(label_font_size, label_line_height, label_padding, label_inset)
    .transform_aggregate(groupby=["binSize"])
    .transform_calculate(
        resolutionLabel="'Bin size: ' + format(datum.binSize, ',') + ' bp'"
    )
    .transform_measure_text(
        field="resolutionLabel", fontSize=label_font_size, as_="labelWidth"
    )
    .encode(x=gs.value(1), y=gs.value(0))
)
tiles = (matrix + resolution).properties(
    name="hiCTiles",
    data=gs.Data(lazy=gs.HicData(type="hic", url=HIC_URL, normalization="KR")),
)

guides = (
    gs.Chart()
    .properties(name="contactGuides")
    .transform_flatten(fields=["_anchors"], as_=["_anchor"])
    .mark_rule(color=LINE_COLOR, strokeDash=[4, 3], clip=True, tooltip=None)
    .encode(
        x2=gs.X2("_anchor"),
        y2=gs.Y2("_anchor"),
        size=gs.Size(
            gs.value(1),
            condition={"param": selected.name, "empty": False, "value": 1.5},
        ),
    )
)
markers = (
    gs.Chart()
    .properties(name="contactMarkers")
    .add_params(*contact_events)
    .mark_point(
        style=ANNOTATION_STYLE,
        size=130,
        fillOpacity=0,
        stroke=LINE_COLOR,
        cursor="pointer",
        clip=True,
    )
    .encode(
        strokeWidth=gs.StrokeWidth(
            gs.value(1.5),
            condition={
                "test": {"param": {"or": [hover.name, selected.name]}, "empty": False},
                "value": 2,
            },
        )
    )
)
labels = (
    gs.Chart()
    .properties(name="contactLabels")
    .add_params(*contact_events)
    .transform_measure_text(field="label", fontSize=11, as_="_labelWidth")
    .transform_calculate(_labelWidth=gs.datum._labelWidth + 6)
    .transform_displace2d(
        key="label",
        x="left",
        y="right",
        width="_labelWidth",
        height=15,
        anchorWidth=16,
        anchorHeight=16,
        as_=["_xDisplacement", "_yDisplacement"],
    )
    .mark_text(
        style=ANNOTATION_STYLE,
        align="center",
        baseline="middle",
        fontWeight="bold",
        size=11,
        color=LINE_COLOR,
        cursor="pointer",
        clip=True,
    )
    .encode(
        text=gs.Text("label"),
        xOffset=gs.XOffset("_xDisplacement").scale(None),
        yOffset=gs.YOffset("_yDisplacement").scale(None),
    )
)
contacts = (
    (guides + markers + labels)
    .properties(name="publishedContacts")
    .encode(
        x=gs.X("left:G"),
        y=gs.Y("right:G"),
        tooltip=[
            gs.Tooltip(field="label", title="Contact"),
            gs.Tooltip(
                expr="'chr1:' + format(datum.left + 1, ',d')", title="Left anchor"
            ),
            gs.Tooltip(
                expr="'chr1:' + format(datum.right + 1, ',d')", title="Right anchor"
            ),
        ],
    )
)
contact_map = gs.layer(tiles, contacts).properties(
    name="hiCTrack",
    title=gs.Title(text="GM12878 Hi-C", style="overlay-title"),
    height=gs.SizeDef(grow=1, minPx=100),
    projection="triangle",
)


# Use the same axis styling for both lazy BigWig signal tracks.
def histone_track(name: str, title: str, filename: str, color: str) -> gs.Chart:
    return (
        gs.Chart(gs.Data(lazy=gs.BigWigData(type="bigwig", url=HISTONE_URL + filename)))
        .properties(
            name=name,
            title=gs.Title(text=title, style="overlay-title"),
            height=40,
            view=gs.ViewConfig(fill="#f8f8f8"),
            axes={"y": gs.Axis(style="igv-axis", title=None)},
        )
        .mark_rect(color=color)
        .encode(
            x=gs.Locus("chrom", "start"),
            x2=gs.SecondaryChromPosDef(chrom="chrom", pos="end"),
            y=gs.Y("score:Q"),
        )
    )


me1 = histone_track(
    "h3k4me1Signal",
    "H3K4me1",
    "wgEncodeBroadHistoneGm12878H3k04me1StdSigV2.bigWig",
    "#7b589d",
)
me3 = histone_track(
    "h3k4me3Signal",
    "H3K4me3",
    "wgEncodeBroadHistoneGm12878H3k4me3StdSig.bigWig",
    "#36788c",
)

gene_font_size = gs.param("geneFontSize", value=10)
gene_intervals = (
    gs.Chart()
    .properties(name="geneIntervals")
    .mark_rule(style=ANNOTATION_STYLE, size=2, clip=True)
    .encode(x=gs.X("start:G"), x2=gs.X2("end:G"))
)
gene_labels = (
    gs.Chart()
    .properties(name="geneLabels")
    .mark_text(
        style=ANNOTATION_STYLE,
        align="center",
        baseline="bottom",
        size=gene_font_size,
        dy=-3,
        clip=True,
    )
    .encode(
        x=gs.X("_center:G").band(0),
        xOffset=gs.XOffset(
            expr="datum._labelLeft + datum._labelWidth / 2 - datum._centerPx",
            scale=None,
        ),
        text=gs.Text("gene"),
    )
)
# Pack interval and label footprints together as the genomic scale changes.
genes = (
    (gene_intervals + gene_labels)
    .properties(
        name="geneTrack",
        data=gs.Data(values=GENES),
        height=gs.Step(step=20),
        viewportHeight=40,
        scales=gs.scales(y=gs.Scale(reverse=True)),
    )
    .add_params(gene_font_size)
    .transform_measure_text(field="gene", fontSize=gene_font_size, as_="_labelWidth")
    .transform_calculate(_center="floor((datum.start + datum.end) / 2)")
    .transform_collect()
    .transform_calculate(
        _centerPx="width * scale('x', datum._center)",
        _labelLeft="clamp(datum._centerPx - datum._labelWidth / 2, 2, max(2, width - datum._labelWidth - 2))",
        _occupiedStart="min(max(0, width * scale('x', datum.start)), datum._labelLeft - 3)",
        _occupiedEnd="max(min(width, width * scale('x', datum.end)), datum._labelLeft + datum._labelWidth + 3)",
    )
    .transform_collect(sort=gs.CompareParams(field="_occupiedStart"))
    .transform_pileup(
        start="_occupiedStart", end="_occupiedEnd", as_="_lane", spacing=0
    )
    .encode(
        y=gs.Y("_lane:O").band(0.25).axis(None),
        tooltip=[
            gs.Tooltip(field="gene", title="Gene"),
            gs.Tooltip(
                expr="'chr1:' + format(datum.start + 1, ',d') + '–' + format(datum.end, ',d')",
                title="Interval",
            ),
        ],
    )
)

anchors = gs.UnitSpec(
    name="contactAnchorRules",
    transform=[gs.FlattenParams(type="flatten", fields=["_anchors"], as_=["_anchor"])],
    mark=gs.RuleProps(type="rule", color=LINE_COLOR, strokeDash=[4, 3], tooltip=None),
    encoding=gs.Encoding(
        x=gs.X("_anchor:G").band(0),
        y=gs.value(0),
        y2=gs.value(1),
        size=gs.Size(
            gs.value(0),
            condition=[
                {"param": selected.name, "empty": False, "value": 1.5},
                {"param": hover.name, "empty": False, "value": 1},
            ],
        ),
    ),
)
tracks = (
    (me1 & me3 & genes)
    .properties(name="lowerTracks", spacing=8)
    .annotate([anchors])
    .resolve_axis(x="shared")
)

chart = (
    (contact_map & tracks)
    .properties(
        assembly="hg19",
        data=gs.Data(values=CONTACTS),
        spacing=8,
        axes={"x": gs.GenomeAxis(orient="bottom", title=None, domain=False)},
        scales=gs.scales(
            x=gs.Scale(
                domain=[
                    gs.ChromosomalLocus(chrom="chr1", pos=169_420_000),
                    gs.ChromosomalLocus(chrom="chr1", pos=169_839_999),
                ]
            )
        ),
    )
    .resolve_axis(x="shared")
    .add_params(hover, selected, palette)
    .transform_identifier()
    .transform_calculate(_anchors="[datum.left, datum.right]")
    .configure(
        style={
            ANNOTATION_STYLE: {
                "tooltip": {
                    "handler": "default",
                    "params": {"genomicCoordinates": {"x": {"mode": "disabled"}}},
                }
            }
        },
    )
)
