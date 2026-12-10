"""Every documentation gallery example must import and serialize to a valid spec.

Building a chart's dict runs it through the generated schema validation path, so
this test doubles as a schema check for the authored examples.
"""

from __future__ import annotations

import ast
import importlib.util
import re
import sys
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urljoin

import pytest

pytestmark = pytest.mark.docs

REPO_ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = REPO_ROOT / "docs" / "examples"


def _load_gallery():
    path = REPO_ROOT / "tools" / "docs_gallery.py"
    spec = importlib.util.spec_from_file_location("_gs_docs_gallery", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _load_gallery_extension():
    path = REPO_ROOT / "docs" / "_ext" / "genomespy_gallery.py"
    spec = importlib.util.spec_from_file_location("_gs_gallery_ext", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _example_paths() -> list[Path]:
    return [p for p in sorted(EXAMPLES_DIR.glob("*.py")) if not p.name.startswith("_")]


def test_gallery_has_examples() -> None:
    assert _example_paths(), "no gallery examples found under docs/examples/"


def test_gallery_configuration_uses_discoverable_arguments() -> None:
    schema_options = {
        "format",
        "from_",
        "layout",
        "padding",
        "resolve",
        "scales",
        "stops",
        "transition",
        "zoom",
    }
    for path in _example_paths():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.keyword)
                and node.arg in schema_options
                and isinstance(node.value, ast.Dict)
            ):
                pytest.fail(
                    f"{path.name}:{node.lineno}: use a named schema object or setter for {node.arg}"
                )


@pytest.mark.parametrize(
    "name",
    [
        "stacked_bar",
        "layered_lollipop",
        "independent_scales",
        "point_styles",
        "diverging_bars",
        "coverage_pileup",
        "geometric_zoom",
        "penguin_brush",
    ],
)
def test_basic_playground_examples_fit_the_embedder(name: str) -> None:
    from importlib import import_module

    module = import_module(f"docs.examples.{name}")
    spec = module.chart._prepare_render().spec
    assert "height" not in spec and "width" not in spec
    assert len(str(spec)) < 5000
    assert (EXAMPLES_DIR / f"{name}.md").is_file()


def test_torus_uses_native_generation_and_shared_legend_selection() -> None:
    from docs.examples.legend_brush_torus import chart

    spec = chart.to_dict()
    assert spec["data"] == {"sequence": {"start": 0, "stop": 1_000_000, "as": "i"}}
    assert spec["width"] == spec["height"] == "container"
    assert spec["params"][0]["bind"] == "legend"
    assert spec["predicates"]["selected"]["param"] == spec["params"][0]["name"]
    for channel in ("opacity", "order"):
        assert spec["encoding"][channel]["condition"]["test"] == {"ref": "selected"}
    assert len(str(spec)) < 5000


@pytest.mark.parametrize(
    ("name", "rows"),
    [
        ("layered_lollipop", 17),
        ("point_styles", 160),
        ("diverging_bars", 60),
        ("coverage_pileup", 99),
        ("geometric_zoom", 200000),
        ("heatmap_with_text", 40000),
    ],
)
def test_synthetic_gallery_tables_use_external_arrow(name: str, rows: int) -> None:
    from importlib import import_module

    import pandas as pd
    import pyarrow as pa

    module = import_module(f"docs.examples.{name}")
    table = module.grid if name == "heatmap_with_text" else module.data
    assert isinstance(table, pd.DataFrame)
    assert len(table) == rows
    prepared = module.chart._prepare_render()
    assert len(str(prepared.spec)) < 5000
    assert "sequence" not in str(prepared.spec)
    assert "arrow://" in str(prepared.spec)
    assert any(
        pa.ipc.open_file(pa.BufferReader(payload)).read_all().num_rows == rows
        for payload in prepared.buffers.values()
    )


def test_basic_playground_examples_keep_their_key_encodings() -> None:
    from docs.examples import (
        coverage_pileup,
        diverging_bars,
        geometric_zoom,
        independent_scales,
        layered_lollipop,
        point_styles,
        stacked_bar,
    )

    stacked = stacked_bar.chart.to_dict()
    assert [t["type"] for t in stacked["transform"]] == ["aggregate", "stack"]
    assert stacked["encoding"]["x2"]["field"] == "yieldEnd"
    assert stacked["config"]["legend"]["direction"] == "horizontal"
    arrows = layered_lollipop.chart.to_dict()["layer"][1]
    assert arrows["layer"][1]["encoding"]["shape"]["scale"]["range"] == [
        "triangle-down",
        "diamond",
        "triangle-up",
    ]
    independent = independent_scales.chart.to_dict()
    assert independent["resolve"] == {
        "scale": {"y": "independent"},
        "axis": {"y": "independent"},
    }
    styles = point_styles.chart.to_dict()
    assert {"shape", "fill", "size", "strokeWidth", "angle"} <= styles[
        "encoding"
    ].keys()
    bars = diverging_bars.chart.to_dict()
    assert bars["encoding"]["y2"] == {"datum": 0}
    assert bars["encoding"]["color"]["scale"]["domain"] == [0]
    coverage = coverage_pileup.chart.to_dict()
    assert coverage["resolve"]["scale"]["x"] == "shared"
    assert [child["transform"][0]["type"] for child in coverage["vconcat"]] == [
        "coverage",
        "pileup",
    ]
    zoom = geometric_zoom.chart.to_dict()
    assert len(geometric_zoom.data) == 200000
    assert "zoomLevel" in zoom["mark"]["size"]["expr"]
    assert zoom["encoding"]["x"]["scale"]["zoom"] is True


def test_penguin_brush_links_scatter_and_filtered_summaries() -> None:
    from docs.examples.penguin_brush import chart

    spec = chart.to_dict()
    assert spec["params"] == [{"name": "brush"}]
    scatter, summaries = spec["hconcat"]
    assert scatter["params"][0]["push"] == "outer"
    assert scatter["params"][0]["select"]["encodings"] == ["x", "y"]
    assert scatter["encoding"]["color"]["condition"]["param"] == "brush"
    assert summaries["transform"][0] == {
        "type": "filter",
        "param": "brush",
        "empty": True,
        "fields": {"x": "Beak Length (mm)", "y": "Beak Depth (mm)"},
    }
    assert spec["resolve"]["scale"]["color"] == "shared"


def test_bam_read_pileup_shares_lazy_data_and_keeps_rows_scrollable() -> None:
    from docs.examples.bam_read_pileup import chart

    spec = chart.to_dict()
    assert "height" not in spec
    assert spec["assembly"] == "hg18"
    assert spec["data"]["lazy"] == {
        "type": "bam",
        "url": "https://data.genomespy.app/sample-data/bamExample.bam",
        "windowSize": 30000,
    }
    assert spec["resolve"]["axis"]["x"] == "shared"
    coverage, reads = spec["vconcat"]
    assert "data" not in coverage and "data" not in reads
    assert coverage["transform"][0]["type"] == "coverage"
    assert reads["transform"][0]["type"] == "pileup"
    assert reads["height"] == {"step": {"expr": "laneHeight"}}
    assert reads["viewportHeight"] == "container"
    assert reads["encoding"]["y"]["scale"]["zoom"] is False
    assert reads["encoding"]["color"]["scale"]["range"] == ["crimson", "orange"]


def test_heatmap_with_text_generates_grid_and_separates_text_colors() -> None:
    from docs.examples.heatmap_with_text import chart, grid

    spec = chart.to_dict()
    assert len(grid) == 40000
    assert grid["i"].tolist() == list(range(40000))
    # The gallery supplies the total height; a fixed plot height clips its guides.
    assert "height" not in spec
    assert [t["type"] for t in spec["transform"]] == [
        "formula",
        "formula",
        "project",
        "formula",
    ]
    assert spec["title"] == "Heatmap with zoomable values"
    assert spec["encoding"]["x"]["type"] == "index"
    assert spec["encoding"]["y"]["type"] == "index"
    assert spec["resolve"]["scale"]["color"] == "independent"
    tiles, values, hint = spec["layer"]
    assert tiles["encoding"]["color"]["scale"]["scheme"] == "viridis"
    assert values["mark"]["fitToBand"] is True
    assert values["encoding"]["color"]["scale"]["range"] == ["white", "black"]
    assert hint["opacity"] == {"unitsPerPixel": [0.1, 0.05], "values": [1, 0]}


def test_tsne_keeps_remote_data_and_zoom_dependent_point_size() -> None:
    from docs.examples.tsne import chart

    spec = chart.to_dict()
    # The gallery supplies the total height, including room for the guides.
    assert "height" not in spec
    assert spec["data"] == {
        "url": "https://genomespy.app/examples/tSNE/tsne.parquet",
        "format": {"type": "parquet"},
    }
    for channel in ("x", "y"):
        assert spec["encoding"][channel]["scale"] == {"domain": [-10, 10], "zoom": True}
    points, notes = spec["layer"]
    assert "data" not in points
    assert points["encoding"]["color"]["field"] == "sample"
    size = points["mark"]["size"]["expr"]
    assert all(name in size for name in ("zoomLevel", "sqrt", "width", "height"))
    assert notes["encoding"]["text"]["field"] == "text"


def test_gallery_root_pixel_sizes_are_owned_by_the_embedder() -> None:
    gallery = _load_gallery()

    for example in gallery.collect_examples():
        assert not isinstance(example.spec.get("width"), (int, float)), example.name
        assert not isinstance(example.spec.get("height"), (int, float)), example.name


def test_pik3ca_lollipop_uses_reactive_collision_displacement() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "pik3ca_tcga_brca_lollipop.py")

    assert example.spec["datasets"]["mutations"][-1]["mutation"] == "G1049R"
    assert example.spec["scales"]["x"] == {"domainMin": 1, "nice": False}
    mutation_view = example.spec["vconcat"][0]
    # Upstream clips only horizontally so anchor extensions reach the protein.
    assert mutation_view["config"]["mark"]["clip"] == "x"
    connectors = mutation_view["vconcat"][2]
    assert connectors["height"] == 20
    assert connectors["layer"][1]["mark"]["y2Offset"] == 20
    assert connectors["layer"][1]["encoding"]["y"] == {"value": 0}
    assert connectors["layer"][1]["encoding"]["y2"] == {"value": 0}
    assert example.spec["spacing"] == mutation_view["spacing"] == 0
    assert example.spec["vconcat"][1]["padding"] == {"top": -5}
    assert mutation_view["transform"][1] == {
        "type": "displace1d",
        "pos": "position",
        "length": 18,
        "as": "xDisplacement",
        "positionFactor": {"expr": "pixelsPerResidue"},
        "extent": {
            "expr": "[0.5,((proteinLength + 0.5) - (25 / max(1,pixelsPerResidue)))]"
        },
    }
    assert mutation_view["encoding"]["xOffset"] == {
        "field": "xDisplacement",
        "type": "quantitative",
        "scale": None,
    }
    assert mutation_view["vconcat"][2]["layer"][1]["encoding"]["xOffset"] == {
        "value": 0
    }
    assert mutation_view["vconcat"][2]["layer"][0]["mark"]["x2Offset"] == 0
    assert "resolve" not in mutation_view
    assert example.spec["resolve"] == {
        "scale": {"x": "shared", "color": "independent"},
        "legend": {"color": "collected"},
    }


def test_hcc_structural_variant_channels_use_typed_conditions() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "hcc1954_sv_cnv.py")

    links = example.spec["vconcat"][0]["layer"][1]
    assert links["encoding"]["size"]["condition"] == [
        {"empty": False, "param": "svHover", "value": 3}
    ]
    assert links["encoding"]["opacity"] == {
        "condition": [{"empty": False, "param": "svHover", "value": 1}],
        "value": 0.5,
    }
    assert links["encoding"]["tooltip"][0] == {
        "expr": (
            "if((datum.INFO.SVTYPE[0] === 'BND'),"
            "replace(datum.ID[0],regexp('_[12]$'),''),datum.ID[0])"
        ),
        "title": "SV ID",
    }


def test_composed_examples_use_fluent_shared_encodings() -> None:
    gallery = _load_gallery()
    dynseq = gallery.collect_example(EXAMPLES_DIR / "dynseq_bqtl.py")
    refseq = gallery.collect_example(EXAMPLES_DIR / "refseq_scored_genes.py")

    baseline = dynseq.spec["templates"]["allele-track"]["layer"][0]
    assert baseline["encoding"] == {
        "color": {"value": "gray"},
        "y": {"datum": 0, "type": "quantitative"},
    }
    transcripts = refseq.spec["layer"][0]
    assert transcripts["encoding"] == {"color": {"value": "#909090"}}


def test_link_example_encodes_dome_heights() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "link_mark.py")

    assert [
        row["y"] for row in example.spec["datasets"][example.spec["data"]["name"]]
    ] == [
        2,
        4,
        6,
        8,
        10,
    ]
    assert example.spec["encoding"]["y"] == {
        "field": "y",
        "type": "quantitative",
        "scale": {"domain": [0, 12]},
        "title": "Height",
    }


def test_sequence_examples_use_typed_sort_and_data_format_helpers() -> None:
    gallery = _load_gallery()
    alignment = gallery.collect_example(EXAMPLES_DIR / "multiple_sequence_alignment.py")
    logo = gallery.collect_example(EXAMPLES_DIR / "sequence_logo.py")

    assert alignment.spec["vconcat"][0]["transform"][2]["sort"] == {
        "field": "count",
        "order": "ascending",
    }
    assert alignment.spec["data"]["format"] == {"type": "fasta"}
    assert logo.spec["transform"][0]["sort"] == {
        "field": "count",
        "order": "ascending",
    }


def test_sequence_logo_zooms_only_along_positions() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "sequence_logo.py").spec
    assert "title" not in spec
    assert spec["encoding"]["x"]["type"] == "index"
    assert spec["encoding"]["x"]["scale"]["zoom"] is True
    assert spec["encoding"]["y"]["scale"] == {"domain": [0, 2], "zoom": False}


def test_alignment_shares_bottom_axis_and_keeps_information_scale_fixed() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "multiple_sequence_alignment.py").spec
    logo, alignment = spec["vconcat"]
    assert spec["resolve"]["scale"]["x"] == "shared"
    assert spec["resolve"]["axis"]["x"] == "shared"
    assert logo["encoding"]["y"]["scale"] == {"domain": [0, 2], "zoom": False}
    assert alignment["encoding"]["y"]["scale"]["zoom"] is False
    for track in (logo, alignment):
        assert "title" not in track
        assert track["encoding"]["x"]["title"] is None


def test_examples_use_typed_axis_and_view_configuration() -> None:
    gallery = _load_gallery()
    composing = gallery.collect_example(EXAMPLES_DIR / "composing_genome_browser.py")
    refseq = gallery.collect_example(EXAMPLES_DIR / "refseq_scored_genes.py")
    stacked = gallery.collect_example(EXAMPLES_DIR / "stacked_genome_browser.py")
    viewport = gallery.collect_example(EXAMPLES_DIR / "scrollable_viewport.py")

    assert composing.spec["axes"] == {"x": {"orient": "top", "title": None}}
    assert refseq.spec["axes"] == {"x": {"title": None}}
    assert stacked.spec["axes"] == {
        "x": {"orient": "bottom", "title": "Genomic position"}
    }
    assert viewport.spec["view"] == {"stroke": "lightgray"}


def test_examples_use_typed_layout_definitions() -> None:
    gallery = _load_gallery()
    ascat = gallery.collect_example(EXAMPLES_DIR / "ascat_fitting.py")
    lollipop = gallery.collect_example(EXAMPLES_DIR / "pik3ca_tcga_brca_lollipop.py")
    upset = gallery.collect_example(EXAMPLES_DIR / "upset_mutations.py")

    def values_for_key(spec: object, key: str) -> list[object]:
        if isinstance(spec, list):
            return [value for item in spec for value in values_for_key(item, key)]
        if not isinstance(spec, dict):
            return []
        return [
            *([spec[key]] if key in spec else []),
            *(value for item in spec.values() for value in values_for_key(item, key)),
        ]

    assert {"grow": 2} in values_for_key(ascat.spec, "height")
    assert {"top": -5} in values_for_key(lollipop.spec, "padding")
    assert {"left": 45} in values_for_key(upset.spec, "padding")


@pytest.mark.parametrize("path", _example_paths(), ids=lambda p: p.stem)
def test_example_builds_valid_spec(path: Path) -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(path)

    assert example.title
    assert isinstance(example.spec, dict)
    assert example.spec, "serialized spec is empty"
    assert (
        "$schema" in example.spec or "mark" in example.spec or "layer" in example.spec
    )


def test_luad_oncoprint_uses_sample_index_scale_and_categorical_genes() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "luad_oncoprint.py")

    assert example.spec["viewportHeight"] == "container"
    assert example.height == 720
    assert example.thumbnail_width == 1100
    center_column, summary_column = example.spec["concat"]
    sample_tracks = center_column["vconcat"][0]
    matrix_panel = sample_tracks["vconcat"][4]
    placeholder, matrix_summary = summary_column["concat"]
    percent_panel, gene_count_panel = matrix_summary["concat"]
    assert example.spec["spacing"] == 2
    assert matrix_summary["spacing"] == 2
    assert percent_panel["width"] == 32
    matrix_layers = matrix_panel["layer"]
    assert matrix_panel["scales"]["y"]["domain"]
    assert matrix_panel["scales"]["y"]["reverse"] is True
    assert matrix_summary["resolve"]["scale"]["y"] == "shared"
    assert sample_tracks["params"] == [
        {
            "name": "sampleRuler",
            "persist": False,
            "ruler": {
                "encodings": ["x"],
                "extent": "container",
                "snap": False,
                "mark": {"opacity": 0.3},
            },
        }
    ]
    assert example.spec["width"] == "container"
    assert sample_tracks["width"] == "container"
    assert all(
        panel["width"] == "container"
        for panel in [
            *sample_tracks["vconcat"][:4],
            matrix_panel,
            *sample_tracks["vconcat"][5:],
        ]
    )

    assert sample_tracks["resolve"]["scale"]["x"] == "shared"
    assert sample_tracks["resolve"]["scale"]["y"] == "independent"
    assert sample_tracks["resolve"]["axis"]["y"] == "independent"
    assert example.spec["resolve"]["scale"] == {"x": "shared", "y": "independent"}
    for layer in matrix_layers:
        assert layer["encoding"]["y"]["field"] == "gene"
        assert layer["encoding"]["y"]["type"] == "nominal"
        assert "axis" not in layer["encoding"]["y"]
    assert matrix_layers[1]["encoding"]["color"]["legend"] is None
    assert sample_tracks["scales"]["x"] == {
        "domain": [-0.5, 342.5],
        "paddingInner": 0,
        "paddingOuter": 0,
        "zoom": True,
    }
    assert sample_tracks["vconcat"][0]["encoding"]["y"]["title"] is None
    spectrum = sample_tracks["vconcat"][1]
    assert spectrum["encoding"]["y"]["title"] is None
    assert spectrum["encoding"]["y"]["scale"]["domain"] == [0, 1]
    assert sample_tracks["vconcat"][2]["encoding"]["y"]["title"] is None
    assert [panel["title"] for panel in sample_tracks["vconcat"][:4]] == [
        {"text": "TMB", "style": "track-title"},
        {"text": "Mutation spectrum", "style": "track-title"},
        {"text": "MSI", "style": "track-title"},
        {"text": "AJCC Stage", "style": "track-title"},
    ]
    sample_layers = [
        *sample_tracks["vconcat"][:4],
        *matrix_layers,
        *sample_tracks["vconcat"][5:],
    ]
    for layer in sample_layers:
        assert layer["encoding"]["x"]["field"] == "sample_order"
        assert layer["encoding"]["x"]["type"] == "index"
        assert layer["encoding"]["x"]["axis"] is None
        assert "x2" not in layer["encoding"]
    sample_labels = center_column["vconcat"][1]
    assert sample_labels["mark"]["type"] == "text"
    assert sample_labels["mark"]["angle"] == 90
    assert sample_labels["mark"]["align"] == "center"
    assert sample_labels["mark"]["baseline"] == "top"
    assert sample_labels["height"] == 80
    assert sample_labels["encoding"]["x"] == {
        "field": "sample_order",
        "type": "index",
        "band": 0,
        "axis": None,
        "title": None,
    }
    assert sample_labels["encoding"]["x2"] == {
        "field": "sample_order",
        "band": 1,
    }
    assert sample_labels["encoding"]["text"] == {
        "field": "sample",
        "type": "nominal",
    }
    for layer in [*matrix_layers[:2], *matrix_layers[3:]]:
        assert "y2" not in layer["encoding"]
    assert len(matrix_layers) == 4
    assert matrix_layers[2]["mark"] == "rect"
    assert matrix_layers[2]["encoding"]["y"]["band"] == 0.5
    assert "y2" not in matrix_layers[2]["encoding"]
    for panel in sample_tracks["vconcat"][:2]:
        expected_transform = {
            "type": "stack",
            "groupby": ["sample_order"],
            "as": ["_y0", "_y1"],
            "field": "count",
        }
        if panel is spectrum:
            expected_transform["offset"] = "normalize"
        assert panel["transform"][0] == expected_transform
    assert percent_panel["encoding"]["x"] == {"value": 1}
    assert percent_panel["mark"]["clip"] == "never"
    assert "scale" not in percent_panel["encoding"]["y"]
    count_layers = gene_count_panel["layer"]
    assert all("scale" not in layer["encoding"]["y"] for layer in count_layers)
    assert all(
        example.spec["datasets"][panel["data"]["name"]]
        for panel in sample_tracks["vconcat"][5:]
    )
    assert len(sample_tracks["vconcat"]) == 8
    assert placeholder["name"] == "summary-placeholder"
    assert placeholder["height"] == 162
    assert "hconcat" not in example.spec


def test_laml_oncoprint_uses_shared_sample_index_scale() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "oncoprint.py")

    assert example.height == 530
    assert example.max_width == 760
    sample_column, percent_column, counts_column = example.spec["concat"]
    tmb, matrix_panel = sample_column["concat"]
    _, percent_panel = percent_column["concat"]
    count_title, counts_panel = counts_column["concat"]
    assert tmb["width"] == matrix_panel["width"] == 400
    gene_scale = {
        "domain": [
            "FLT3",
            "DNMT3A",
            "NPM1",
            "IDH2",
            "IDH1",
            "TET2",
            "RUNX1",
            "NRAS",
            "TP53",
            "CEBPA",
        ],
        "reverse": True,
        "padding": 0.08,
    }
    assert matrix_panel["scales"]["y"] == gene_scale
    assert percent_panel["scales"]["y"] == gene_scale
    assert counts_panel["scales"]["y"] == gene_scale
    assert matrix_panel["params"] == [
        {
            "name": "sampleRuler",
            "persist": False,
            "ruler": {
                "encodings": ["x"],
                "snap": False,
                "mark": {"opacity": 0.3},
            },
        }
    ]
    assert tmb["encoding"]["color"]["legend"] is None
    assert matrix_panel["layer"][1]["encoding"]["color"]["legend"]["columns"] == 3

    assert example.spec["resolve"]["scale"] == {
        "x": "independent",
        "y": "independent",
    }
    assert sample_column["resolve"]["scale"] == {
        "x": "shared",
        "y": "independent",
    }
    assert sample_column["scales"]["x"] == {
        "domain": [-0.5, 192.5],
        "paddingInner": 0,
        "paddingOuter": 0,
        "zoom": True,
    }
    assert "scales" not in example.spec
    assert "resolve" not in counts_panel
    for layer in [tmb, *matrix_panel["layer"]]:
        assert layer["encoding"]["x"]["field"] == "sample_order"
        assert layer["encoding"]["x"]["type"] == "index"
        assert "x2" not in layer["encoding"]
    assert tmb["transform"][0] == {
        "type": "stack",
        "groupby": ["sample_order"],
        "as": ["_y0", "_y1"],
        "field": "count",
    }
    count_bars = counts_panel["layer"][1]
    assert count_bars["transform"][0] == {
        "type": "stack",
        "groupby": ["gene"],
        "as": ["_x0", "_x1"],
        "field": "count",
    }
    assert percent_panel["encoding"]["x"] == {"value": 1}
    assert "scale" not in percent_panel["encoding"]["y"]
    assert all("scale" not in layer["encoding"]["y"] for layer in counts_panel["layer"])
    assert [
        row["label"] for row in example.spec["datasets"][percent_panel["data"]["name"]]
    ] == [
        "27%",
        "25%",
        "17%",
        "10%",
        "9%",
        "9%",
        "8%",
        "8%",
        "8%",
        "7%",
    ]
    assert count_title["encoding"]["x"] == {"value": 0.5}


def test_oncoprint_examples_include_data_provenance() -> None:
    gallery = _load_gallery()
    laml = gallery.collect_example(EXAMPLES_DIR / "oncoprint.py")
    luad = gallery.collect_example(EXAMPLES_DIR / "luad_oncoprint.py")

    for example in (laml, luad):
        prose = " ".join(example.prose.split())
        assert ":::{admonition} Data use and provenance" in prose
        assert "TCGA" in prose
        assert "During data loading" in prose
        assert "GenomeSpy then renders" in prose
    assert "maftools" in laml.prose
    assert "pyoncoprint" in luad.prose
    assert "default ODbL" in luad.prose
    assert "Broad GDAC notice" in luad.prose
    assert "retracted in 2024" in luad.prose


@pytest.mark.parametrize(
    ("filename", "source"),
    [
        ("manhattan_plot.py", "HapMap"),
        ("volcano_plot.py", "HapMap"),
        ("airway_ma_plot.py", "GSE52778"),
        ("airway_volcano_plot.py", "GSE52778"),
    ],
)
def test_association_and_expression_plots_include_data_provenance(
    filename: str, source: str
) -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / filename)
    prose = " ".join(example.prose.split())

    assert ":::{admonition} Data use and provenance" in prose
    assert source in prose
    assert "During data loading" in prose
    assert "GenomeSpy then renders" in prose
    if filename.startswith("airway_"):
        assert "Bioconnector workshops" in prose
        assert "lengthScaledTPM" in prose
        assert "CC BY-NC-SA 4.0" in prose


@pytest.mark.parametrize(
    ("filename", "initial_size"),
    [
        ("volcano_plot.py", 16),
        ("airway_ma_plot.py", 14),
        ("airway_volcano_plot.py", 14),
    ],
)
def test_ma_and_volcano_points_grow_gently_when_zoomed(
    filename: str, initial_size: int
) -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / filename)
    points = next(
        layer for layer in example.spec["layer"] if layer["mark"]["type"] == "point"
    )

    assert points["mark"]["size"] == {
        "expr": f"min(({initial_size} * pow(zoomLevel,0.75)),64)"
    }


@pytest.mark.parametrize(
    ("filename", "effect_param", "significance_param", "classification"),
    [
        (
            "volcano_plot.py",
            "hapmapEffectCutoff",
            "hapmapSignificanceCutoff",
            "association",
        ),
        (
            "airway_volcano_plot.py",
            "airwayVolcanoEffectCutoff",
            "airwayVolcanoSignificanceCutoff",
            "direction",
        ),
        (
            "airway_ma_plot.py",
            "airwayMaEffectCutoff",
            "airwayMaSignificanceCutoff",
            "direction",
        ),
    ],
)
def test_ma_and_volcano_thresholds_drive_point_classification(
    filename: str,
    effect_param: str,
    significance_param: str,
    classification: str,
) -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / filename).spec

    assert [param["name"] for param in spec["params"]] == [
        effect_param,
        significance_param,
    ]
    assert all(param["bind"]["input"] == "range" for param in spec["params"])

    points = next(layer for layer in spec["layer"] if layer["mark"]["type"] == "point")
    classification_formula = next(
        transform
        for transform in points["transform"]
        if transform.get("as") == classification
    )
    assert classification_formula["type"] == "formula"
    assert classification_formula["as"] == classification
    assert effect_param in classification_formula["expr"]
    assert significance_param in classification_formula["expr"]

    rule_expressions = {
        transform["expr"]
        for layer in spec["layer"]
        if layer.get("mark", {}).get("type") == "rule"
        for transform in layer.get("transform", [])
        if transform["type"] == "formula"
    }
    assert f"(datum.side * {effect_param})" in rule_expressions
    if "volcano" in filename:
        assert significance_param in rule_expressions


def test_gallery_examples_do_not_render_data_previews() -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()

    for example in gallery.collect_examples():
        markdown = extension._detail_md(example, "https://example.test/bundle.js")
        assert "## Data preview" not in markdown
        assert "gs-data-preview" not in markdown


def test_gallery_code_snippets_hide_internal_layout_metadata() -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    example = gallery.collect_example(EXAMPLES_DIR / "airway_ma_plot.py")

    markdown = extension._detail_md(example, "https://example.test/bundle.js")

    assert "META = {" not in markdown
    assert "LOG2FC_CUTOFF = 1.0" in markdown


@pytest.mark.parametrize(
    ("prefix", "x_field", "y_field"),
    [
        ("volcano", "log2fc", "neglog10_pvalue_plot"),
        ("ma", "log10_base_mean", "log2fc"),
    ],
)
def test_airway_callouts_share_displaced_layout(
    prefix: str, x_field: str, y_field: str
) -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / f"airway_{prefix}_plot.py").spec
    annotations = next(
        layer for layer in spec["layer"] if layer.get("name") == f"{prefix}-annotations"
    )
    transforms = annotations["transform"]
    assert [t["type"] for t in transforms] == [
        "filter",
        "measureText",
        "formula",
        "collect",
        "filter",
        "displace2d",
        "formula",
        "formula",
        "formula",
    ]
    displacement = transforms[5]
    assert displacement["key"] == "ensgene"
    assert (displacement["x"], displacement["y"]) == (x_field, y_field)
    assert displacement["as"] == ["label_dx", "label_dy"]
    assert displacement["width"] == transforms[1]["as"]
    assert "domain('x')" in transforms[4]["expr"]
    assert "domain('y')" in transforms[4]["expr"]
    rule, label = annotations["layer"]
    assert rule["mark"]["type"] == "rule"
    assert rule["encoding"]["x2"] == {"field": x_field}
    assert rule["encoding"]["y2"] == {"field": y_field}
    assert label["encoding"]["text"]["field"] == f"{prefix}_label"
    assert label["mark"]["align"] == "center"
    assert label["mark"]["baseline"] == "middle"
    assert label["mark"]["size"] == transforms[1]["fontSize"]
    assert label["mark"]["fontWeight"] == transforms[1]["fontWeight"]
    for channel, axis in [("xOffset", "dx"), ("yOffset", "dy")]:
        assert label["encoding"][channel] == {
            "field": f"label_{axis}",
            "type": "quantitative",
            "scale": None,
        }
        assert rule["encoding"][channel] == {
            "field": f"leader_{axis}",
            "type": "quantitative",
            "scale": None,
        }
    assert "x2Offset" not in rule["encoding"]
    assert "y2Offset" not in rule["encoding"]


@pytest.mark.parametrize("filename", ["airway_volcano_plot.py", "airway_ma_plot.py"])
def test_airway_point_tooltips_exclude_plotting_helpers(filename: str) -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / filename)
    points = next(
        layer for layer in example.spec["layer"] if layer["mark"]["type"] == "point"
    )

    assert [field["field"] for field in points["encoding"]["tooltip"]] == [
        "ensgene",
        "base_mean",
        "log2fc",
        "pvalue",
        "padj",
        "neglog10_pvalue",
        "neglog10_padj",
        "direction",
    ]


def test_sashimi_plot_uses_direct_data_urls() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "sashimi_plot.py")

    bigwig_url = example.spec["layer"][0]["data"]["lazy"]["url"]
    bed_url = example.spec["layer"][1]["data"]["url"]

    assert "//splice_junction" not in bigwig_url
    assert bigwig_url.endswith(".bigWig")
    assert bed_url.endswith(".SJ.out.bed")
    assert "encoding" not in example.spec["layer"][1]


def test_dynseq_uses_fasta_coordinate_lookup_and_sequence_logos() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "dynseq_bqtl.py")

    assert example.spec["data"]["lazy"]["type"] == "indexedFasta"
    assert example.spec["vconcat"] == [
        {
            "params": {"allele": "ref"},
            "import": {"template": "allele-track"},
        },
        {
            "params": {"allele": "alt"},
            "import": {"template": "allele-track"},
        },
    ]

    template = example.spec["templates"]["allele-track"]
    assert template["transform"][0]["type"] == "coordinateLookup"
    assert template["transform"][0]["from"]["data"]["lazy"]["type"] == "bigwig"
    assert template["transform"][0]["key"] == ["chrom", "pos"]
    assert template["transform"][0]["values"] == ["score"]

    logo = template["layer"][1]
    assert logo["mark"]["type"] == "text"
    assert logo["mark"]["logoLetters"] is True
    assert logo["mark"]["fitToBand"] is True
    assert logo["encoding"]["text"]["field"] == "base"
    assert logo["encoding"]["y2"]["field"] == "score"
    assert logo["encoding"]["tooltip"] == [
        {"field": "base", "type": "nominal"},
        {"field": "score", "type": "quantitative"},
    ]


def test_adaptive_dynseq_crossfades_bars_and_sequence_logos() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "dynseq_adaptive_bqtl.py")

    assert example.thumbnail_x_domain == [
        {"chrom": "chr22", "pos": 43720912},
        {"chrom": "chr22", "pos": 43720947},
    ]
    assert example.thumbnail_stage_width == 696
    assert example.thumbnail_fit is False
    assert example.thumbnail_width is None
    assert len(example.spec["vconcat"]) == 2

    reference, alternate = example.spec["vconcat"]
    assert reference["title"]["text"] == "Reference allele (C)"
    assert alternate["title"]["text"] == "Alternate allele (G)"

    bars = reference["layer"][1]
    assert bars["opacity"] == {
        "unitsPerPixel": [0.09, 0.055],
        "values": [0, 1],
    }
    assert bars["layer"][0]["mark"] == "rect"
    assert bars["layer"][0]["encoding"]["y2"]["field"] == "score"
    assert bars["layer"][1]["mark"]["type"] == "text"
    assert "logoLetters" not in bars["layer"][1]["mark"]
    assert bars["layer"][1]["mark"]["fitToBand"] is True
    assert bars["layer"][1]["encoding"]["text"]["field"] == "base"

    logo = reference["layer"][2]
    assert logo["opacity"] == {
        "unitsPerPixel": [0.09, 0.055],
        "values": [1, 0],
    }
    assert logo["mark"]["logoLetters"] is True
    assert logo["encoding"]["y2"]["field"] == "score"
    assert all(
        track["data"]["lazy"]["type"] == "indexedFasta"
        for track in (reference, alternate)
    )


def test_gistic_includes_scores_thresholds_and_lesion_regions() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "tcga_ov_gistic.py")

    assert example.spec["assembly"] == "hg19"
    assert example.thumbnail_width is None
    assert len(example.spec["vconcat"]) == 3

    score_track, lesion_track, gene_track = example.spec["vconcat"]
    assert [layer["name"] for layer in score_track["layer"]] == [
        "zero-line",
        "q-value-rects",
        "q-value-thresholds",
    ]
    assert (
        len(example.spec["datasets"][score_track["layer"][1]["data"]["name"]]) == 90_240
    )
    assert lesion_track["name"] == "gistic-all-lesions"
    assert len(example.spec["datasets"][lesion_track["data"]["name"]]) == 146
    assert [transform["type"] for transform in lesion_track["transform"]] == [
        "regexExtract",
        "filter",
        "regexFold",
        "regexExtract",
        "project",
    ]
    assert lesion_track["encoding"]["opacity"]["field"] == "Segment type"
    assert lesion_track["encoding"]["size"]["field"] == "Segment type"
    assert gene_track["name"] == "refseq-genes"
    assert gene_track["layer"][0]["opacity"]["unitsPerPixel"] == [100000, 40000]
    assert [transform["type"] for transform in gene_track["transform"]] == [
        "linearizeGenomicCoordinate",
        "collect",
        "pileup",
        "filter",
    ]
    assert gene_track["layer"][1]["transform"][-1]["type"] == "filterScoredLabels"
    assert gene_track["layer"][1]["mark"]["clip"] == "x"
    assert gene_track["encoding"]["y"]["scale"]["paddingOuter"] == 0.5
    assert gene_track["padding"] == {"top": 10}
    assert "offset" not in gene_track["transform"][0]
    assert len(example.spec["datasets"][gene_track["data"]["name"]]) == 29_599
    assert example.spec["resolve"]["scale"] == {"x": "shared", "y": "independent"}
    assert example.spec["scales"]["x"]["domain"] == [
        {"chrom": "chr1"},
        {"chrom": "chrY"},
    ]
    assert "https://data.genomespy.app" not in str(example.spec)


def test_rainfall_includes_shared_refseq_annotation_track() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "rainfall_plot.py")

    assert example.spec["assembly"] == "hg19"
    assert example.thumbnail_width == 980
    assert [view["name"] for view in example.spec["vconcat"]] == [
        "rainfall-track",
        "refseq-genes",
    ]
    assert example.spec["resolve"] == {
        "scale": {"x": "shared", "y": "independent"},
        "axis": {"x": "shared", "y": "independent"},
    }
    assert (
        example.spec["vconcat"][0]["layer"][0]["encoding"]["color"]["legend"]["orient"]
        == "top-right"
    )
    gene_track = example.spec["vconcat"][1]
    assert gene_track["title"]["offset"] == 8
    assert gene_track["layer"][0]["mark"]["style"] == "arrow-block"
    assert gene_track["layer"][0]["opacity"]["unitsPerPixel"] == [100000, 40000]
    assert gene_track["layer"][1]["transform"][-1]["type"] == "filterScoredLabels"
    assert gene_track["layer"][1]["mark"]["clip"] == "x"
    assert gene_track["encoding"]["y"]["scale"]["paddingOuter"] == 0.5
    assert gene_track["padding"] == {"top": 10}
    assert "offset" not in gene_track["transform"][0]
    assert len(example.spec["datasets"][gene_track["data"]["name"]]) == 29_599
    assert "offset" not in gene_track["layer"][0]["encoding"]["x"]
    rainfall_layers = example.spec["vconcat"][0]["layer"]
    assert all(layer["encoding"]["x"]["offset"] == 1 for layer in rainfall_layers)
    assert example.spec["scales"]["x"]["domain"] == [
        {"chrom": "chr1"},
        {"chrom": "chrY"},
    ]


def test_bam_example_uses_full_alignment_dataflow() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "bam_read_alignments.py")

    assert example.spec["assembly"] == "hg38"
    assert example.spec["data"]["lazy"]["type"] == "bam"
    assert example.spec["data"]["lazy"]["windowSize"] == {"expr": "windowSize"}
    assert [param["name"] for param in example.spec["params"]] == [
        "minMapq",
        "minBaseQuality",
        "windowSize",
    ]
    assert [panel["name"] for panel in example.spec["vconcat"]] == [
        "coverage",
        "read-alignments",
    ]
    assert [layer["name"] for layer in example.spec["vconcat"][0]["layer"]] == [
        "depth",
        "mismatch-summary",
        "insertion-summary",
    ]
    read_spec = example.spec["vconcat"][1]
    assert read_spec["viewportHeight"] == "container"
    assert read_spec["layer"][0]["layer"][0]["mark"]["type"] == "arrow"
    zoom_message = read_spec["layer"][1]
    assert zoom_message["name"] == "zoom-message"
    assert example.spec["datasets"][zoom_message["data"]["name"]] == [{}]
    assert all("data" not in layer for layer in zoom_message["layer"])
    assert [transform["type"] for transform in example.spec["transform"]] == [
        "filter",
        "formula",
        "pileup",
    ]
    assert "flattenCigar" in str(example.spec)
    assert "alignmentMismatches" in str(example.spec)


def test_stacked_genome_browser_uses_shared_hg38_locus() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "stacked_genome_browser.py")

    assert example.spec["assembly"] == "hg38"
    assert example.spec["scales"]["x"]["domain"] == [
        {"chrom": "chr7", "pos": 55100000},
        {"chrom": "chr7", "pos": 55120000},
    ]
    assert example.spec["resolve"] == {
        "scale": {"x": "shared", "y": "independent", "color": "independent"},
        "axis": {"x": "shared", "y": "independent"},
        "legend": {"color": "collected"},
    }
    assert example.spec["axes"] == {
        "x": {"orient": "bottom", "title": "Genomic position"}
    }
    assert len(example.spec["vconcat"]) == 5

    tracks = example.spec["vconcat"]
    assert [track["name"] for track in tracks] == [
        "gc-content",
        "phylop-100way",
        "ccre",
        "sequence",
        "refseq-track",
    ]
    assert [track["title"] for track in tracks] == [
        {"text": "GC (%)", "style": "track-title"},
        {"text": "phyloP", "style": "track-title"},
        {"text": "cCRE", "style": "track-title"},
        {"text": "Sequence", "style": "track-title"},
        {"text": "Genes", "style": "track-title"},
    ]
    assert tracks[0]["encoding"]["y"]["axis"]["title"] is None
    assert tracks[1]["encoding"]["y"]["axis"]["title"] is None
    assert [track["data"]["lazy"]["type"] for track in tracks[:2]] == [
        "bigwig",
        "bigwig",
    ]
    assert tracks[2]["stops"] == [{"expr": "(1000000 / max(width,1))"}]
    assert tracks[2]["multiscale"][0]["mark"]["text"] == "Zoom in to see cCREs"
    ccre_marks = tracks[2]["multiscale"][1]
    assert ccre_marks["data"]["lazy"] == {
        "type": "bigbed",
        "url": "https://data.genomespy.app/sample-data/encodeCcreCombined.hg38.bb",
        "windowSize": 1_000_000,
    }
    assert tracks[3]["data"]["lazy"]["windowSize"] == 30_000
    assert "y" not in ccre_marks["encoding"]
    assert "y" not in tracks[3]["encoding"]
    assert ccre_marks["encoding"]["color"]["legend"] == {
        "columns": 2,
        "title": "cCRE type",
    }
    assert tracks[3]["encoding"]["color"] == {
        "field": "base",
        "type": "nominal",
        "scale": {
            "domain": ["A", "C", "T", "G", "N"],
            "range": ["#7BD56C", "#FF9B9B", "#86BBF1", "#FFC56C", "#E0E0E0"],
        },
        "legend": {"columns": 2, "title": "DNA base"},
    }
    assert tracks[3]["transform"][1] == {
        "type": "formula",
        "as": "base",
        "expr": "upper(datum.base)",
    }
    assert [field["field"] for field in tracks[0]["encoding"]["tooltip"]] == [
        "chrom",
        "start",
        "end",
        "score",
    ]
    assert [field["field"] for field in ccre_marks["encoding"]["tooltip"]] == [
        "name",
        "ucscLabel",
        "chrom",
        "chromStart",
        "chromEnd",
    ]
    assert [field["field"] for field in tracks[3]["encoding"]["tooltip"]] == [
        "chrom",
        "pos",
        "base",
    ]
    assert "tooltip" not in tracks[3]["layer"][1]["mark"]
    assert tracks[4]["data"]["url"].endswith("refSeqGenes-hg38-release232.tsv.gz")
    assert tracks[4]["transform"][-1] == {
        "type": "filter",
        "expr": "(datum._lane < 3)",
    }


def test_ascat_segmentation_has_three_aligned_tracks() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "ascat_copy_number.py").spec

    assert spec["assembly"] == "hg18"
    assert spec["resolve"]["axis"]["x"] == "shared"
    assert [track["name"] for track in spec["vconcat"]] == [
        "copyNumberTrack",
        "logRTrack",
        "bafTrack",
    ]
    assert spec["encoding"]["x"] == {
        "chrom": "chr",
        "pos": "startpos",
        "type": "locus",
        "scale": {"type": "locus"},
    }
    assert spec["encoding"]["x2"]["offset"] == 1


def test_ascat_fitting_uses_cross_grid_and_linked_fit_parameters() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "ascat_fitting.py").spec

    assert spec["assembly"] == "hg19"
    assert [param["name"] for param in spec["params"]] == [
        "minLength",
        "selectedFit",
        "sample",
        "gamma",
        "downweightBalanced",
        "fitBothAlleles",
    ]
    sunrise = spec["vconcat"][0]
    assert [transform["type"] for transform in sunrise["transform"][:2]] == [
        "cross",
        "cross",
    ]
    assert sunrise["params"][0]["push"] == "outer"
    assert sunrise["params"][0]["ruler"]["encodings"] == ["x", "y"]
    assert len(spec["datasets"]["ascat-solutions"]) == 9
    assert [transform["type"] for transform in spec["transform"]][-1] == ("identifier")


def test_six_frame_translation_uses_lookup_windows_and_strand_template() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "six_frame_translation.py").spec

    assert spec["assembly"] == "hg38"
    assert len(spec["datasets"]["geneticCode"]) == 64
    translation = spec["vconcat"][1]
    assert [transform["type"] for transform in translation["transform"]] == [
        "formula",
        "lookup",
        "window",
        "filter",
        "formula",
    ]
    assert translation["transform"][2]["ops"] == ["lead"] * 4
    assert [view["params"]["strand"] for view in translation["layer"]] == [
        "forward",
        "reverse",
    ]
    assert "amino-acid-translation" in translation["templates"]


def test_hcc1954_uses_vcf_self_lookup_and_copy_number_track() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "hcc1954_sv_cnv.py").spec

    assert spec["assembly"] == "hg38"
    assert [track["name"] for track in spec["vconcat"]] == [
        "sv-link-layers",
        "copy-numbers",
    ]
    sv_track = spec["vconcat"][0]
    assert sv_track["data"]["format"]["type"] == "vcf"
    lookup = next(
        transform
        for transform in sv_track["transform"]
        if transform["type"] == "lookup"
    )
    assert lookup["from"] == {"source": "input"}
    assert lookup["as"] == ["mateChrom", "matePos", "mateOrder"]
    assert sv_track["layer"][0]["transform"][0]["type"] == "regexFold"
    assert spec["vconcat"][1]["encoding"]["color"]["field"] == ("relative_copy_ratio")


def test_refseq_example_preserves_nested_semantic_zoom_layers() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "refseq_scored_genes.py").spec

    assert [layer["name"] for layer in spec["layer"]] == [
        "transcripts",
        "symbols",
    ]
    assert spec["layer"][0]["opacity"]["unitsPerPixel"] == [100000, 40000]
    assert [transform["type"] for transform in spec["layer"][1]["transform"]] == [
        "measureText",
        "filterScoredLabels",
    ]
    arrows = spec["layer"][1]["layer"][1]
    assert arrows["encoding"]["dx"]["scale"] is None


def test_composed_genome_browser_imports_four_release_pinned_tracks() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "composing_genome_browser.py").spec

    assert spec["assembly"] == "hg38"
    assert spec["scales"]["x"]["domain"] == [
        {"chrom": "chr20", "pos": 10006452},
        {"chrom": "chr20", "pos": 10006533},
    ]
    assert spec["axes"]["x"] == {"orient": "top", "title": None}
    assert spec["resolve"]["axis"]["x"] == "shared"
    urls = [view["import"]["url"] for view in spec["vconcat"]]
    assert all("/d2e9bd71/" in url for url in urls)
    assert [url.rsplit("/", 1)[-1] for url in urls] == [
        "cytobands.json",
        "indexed-fasta-six-frame-translation.json",
        "bam-read-alignments.json",
        "scored-refSeq-genes.json",
    ]


def test_upset_plot_derives_and_aligns_exact_set_intersections() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "upset_mutations.py")
    spec = example.spec

    assert example.category == "Set intersections"
    assert [transform["type"] for transform in spec["transform"]] == [
        "regexFold",
        "setIntersection",
        "filter",
        "formula",
        "window",
        "collect",
        "formula",
        "window",
        "window",
    ]
    assert spec["transform"][1] == {
        "type": "setIntersection",
        "element": "Identifier",
        "set": "set",
        "membership": "membership",
    }
    assert spec["spec"]["name"] == "combination-matrix"
    assert spec["surround"]["top"][0]["name"] == "intersection-sizes"
    assert spec["surround"]["left"][0]["name"] == "set-sizes"
    assert "concat" not in spec
    assert spec["scales"]["x"] == {"paddingInner": 0.22, "paddingOuter": 0.12}
    assert spec["scales"]["y"] == {"paddingInner": 0.16, "paddingOuter": 0.08}
    assert spec["surround"]["top"][0]["scales"]["y"] == {
        "zero": True,
        "nice": True,
        "padding": 0.12,
        "domainMin": 0,
    }


def test_multiple_sequence_alignment_configures_shared_x_scale_once() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "multiple_sequence_alignment.py").spec

    assert spec["scales"]["x"] == {
        "domain": [190, 230],
        "zoom": {"extent": "data"},
    }
    assert spec["transform"] == [{"type": "flattenSequence"}]
    assert "scale" not in spec["vconcat"][0]["encoding"]["x"]
    assert "scale" not in spec["vconcat"][1]["encoding"]["x"]
    assert spec["vconcat"][0]["encoding"]["x"]["type"] == "index"
    assert spec["vconcat"][1]["encoding"]["x"]["type"] == "index"
    expected_base_color = {
        "field": "sequence",
        "type": "nominal",
        "scale": {
            "domain": ["A", "C", "T", "G", "N", "-"],
            "range": [
                "#4FBF45",
                "#4D96E8",
                "#E85F78",
                "#E8B322",
                "#BDBDBD",
                "#f5f5f5",
            ],
        },
        "legend": None,
    }
    assert spec["vconcat"][1]["encoding"]["color"] == expected_base_color
    assert spec["vconcat"][1]["layer"][1]["encoding"]["color"] == {"value": "black"}


def test_p53_sequence_comparison_uses_linked_summary_and_overview() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "p53_sequence_comparison.py")
    spec = example.spec

    assert spec["width"] == "container"
    assert example.height == 850
    assert spec["spacing"] == 2
    assert spec["resolve"]["legend"] == {"color": "collected"}
    assert spec["config"]["legend"]["orient"] == "bottom"
    assert spec["config"]["legend"]["layout"] == {"anchor": "middle"}
    assert len(spec["datasets"]) == 1
    assert spec["transform"] == [
        {
            "type": "flattenSequence",
            "as": ["position", "residue"],
        },
        {
            "type": "formula",
            "as": "position",
            "expr": "(datum.position + 1)",
        },
    ]
    records = spec["datasets"][spec["data"]["name"]]
    assert len(records) == 34
    assert {len(record["sequence"]) for record in records} == {438}
    details, overview_group = spec["vconcat"]
    assert details["params"] == [
        {
            "name": "positionRuler",
            "persist": False,
            "ruler": {
                "encodings": ["x"],
                "extent": "container",
                "snap": False,
                "mark": {
                    "opacity": 0.4,
                    "stroke": "#30343b",
                    "strokeWidth": 1,
                },
            },
        }
    ]
    gap_free, conservation, logo, sequences = details["vconcat"]
    assert all("data" not in view for view in details["vconcat"])
    assert [gap_free["title"]["text"], conservation["title"]["text"]] == [
        "Gap-free",
        "Conservation",
    ]
    assert gap_free["transform"] == [
        {
            "type": "formula",
            "as": "hasResidue",
            "expr": "if((datum.residue === '-'),0,1)",
        },
        {
            "type": "aggregate",
            "as": ["gapFree"],
            "fields": ["hasResidue"],
            "groupby": ["position"],
            "ops": ["mean"],
        },
    ]
    assert gap_free["padding"]["bottom"] == 8
    assert conservation["encoding"]["color"]["scale"] == {
        "domain": [0, 1],
        "scheme": "viridis",
    }
    assert conservation["encoding"]["color"]["legend"]["title"] == "Conservation"
    assert conservation["transform"][0] == {
        "type": "filter",
        "expr": "(datum.residue !== '-')",
    }
    assert conservation["transform"][1] == {
        "type": "aggregate",
        "groupby": ["position", "residue"],
    }
    assert conservation["transform"][2] == {
        "type": "window",
        "ops": ["sum", "row_number"],
        "as": ["nonGapCount", "rank"],
        "fields": ["count", None],
        "frame": [None, None],
        "groupby": ["position"],
        "sort": {
            "field": ["count", "residue"],
            "order": ["descending", "ascending"],
        },
    }
    assert conservation["transform"][-1] == {
        "type": "formula",
        "as": "conservation",
        "expr": "(datum.count / datum.nonGapCount)",
    }
    assert "title" not in logo
    assert logo["transform"][-1]["offset"] == "normalize"
    assert logo["mark"]["logoLetters"] is True
    assert sequences["viewportHeight"] == 380
    assert sequences["layer"][0]["encoding"]["color"]["legend"] == {
        "columns": 11,
        "title": "Amino acid",
    }
    assert all(
        encoding["x"]["title"] is None
        for encoding in (
            gap_free["encoding"],
            conservation["encoding"],
            logo["encoding"],
            sequences["layer"][0]["encoding"],
        )
    )

    overview = overview_group["vconcat"][0]
    assert "title" not in overview
    assert overview["encoding"]["x"]["title"] is None
    assert overview["encoding"]["x"]["scale"]["domain"] == [1, 439]
    brush_mark = overview["params"][0]["select"]["mark"]
    assert brush_mark["fillOpacity"] == 0.28
    assert brush_mark["strokeWidth"] == 1.5
    assert overview["params"][0]["push"] == "outer"


def test_cytobands_suppresses_legends_to_preserve_the_ideogram() -> None:
    gallery = _load_gallery()
    spec = gallery.collect_example(EXAMPLES_DIR / "cytobands.py").spec

    assert all(
        layer["encoding"]["color"]["legend"] is None for layer in spec["layer"][:2]
    )


def test_manhattan_plot_uses_canonical_hg18_points() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "manhattan_plot.py")

    assert example.spec["assembly"] == "hg18"
    assert "genomes" not in example.spec
    assert "vconcat" not in example.spec
    point_data = example.spec["datasets"][example.spec["data"]["name"]]
    assert {row["chrom"] for row in point_data} <= {
        *(f"chr{number}" for number in range(1, 23)),
        "chrX",
    }

    threshold = example.spec["params"][0]
    assert threshold["name"] == "manhattanSignificanceCutoff"
    assert threshold["bind"]["input"] == "range"
    assert "transform" not in example.spec["layer"][0]
    assert example.spec["layer"][0]["encoding"]["y"]["datum"] == {
        "expr": "manhattanSignificanceCutoff"
    }
    assert example.spec["layer"][3]["transform"] == [
        {"type": "collect"},
        {
            "type": "filter",
            "expr": "(datum.neglog >= manhattanSignificanceCutoff)",
        },
    ]
    assert example.spec["layer"][3]["mark"]["color"] == "#c53b2c"


def test_brush_gallery_links_one_overview_to_three_detail_tracks() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "brush_linked_genome_tracks.py")
    spec = example.spec

    assert spec["params"] == [{"name": "brush"}]
    assert spec["resolve"] == {
        "scale": {"x": "independent", "y": "independent"},
        "axis": {"x": "independent", "y": "independent"},
    }

    overview = spec["vconcat"][0]
    assert overview["resolve"] == {"scale": {"x": "excluded"}}
    assert overview["padding"] == {"top": 24}
    brush = overview["vconcat"][0]["params"][0]
    assert brush["name"] == "brush"
    assert brush["push"] == "outer"
    assert brush["persist"] is False
    assert brush["select"]["type"] == "interval"
    assert brush["select"]["encodings"] == ["x"]
    assert brush["select"]["mark"]["clip"] is False

    detail_tracks = spec["vconcat"][1:]
    assert [track["name"] for track in detail_tracks] == [
        "association-strength",
        "effect-size",
        "z-score",
    ]
    expected_domain = {
        "param": "brush",
        "initial": [
            {"chrom": "chr5", "pos": 0},
            {"chrom": "chr5", "pos": 180_857_866},
        ],
    }
    effect_baseline, effect_points = detail_tracks[1]["layer"]
    assert effect_baseline["mark"]["type"] == "rule"
    assert effect_baseline["encoding"]["y"]["field"] == "EFFECTSIZE"
    assert effect_baseline["encoding"]["y"]["scale"]["domain"] == [-3, 3]
    assert spec["datasets"][effect_baseline["data"]["name"]] == [{"EFFECTSIZE": 0}]
    assert effect_points["mark"]["type"] == "point"
    assert all(
        track["encoding"]["x"]["scale"]["domain"] == expected_domain
        for track in [detail_tracks[0], effect_points, detail_tracks[2]]
    )
    assert all("params" not in track for track in detail_tracks)
    assert all("title" not in track for track in detail_tracks)


def test_gallery_index_lists_every_example_in_hidden_navigation(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Toctrees feed the sidebar; the cards above are the visible listing."""
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    examples = gallery.collect_examples()
    monkeypatch.setattr(
        extension.core,
        "thumb_filename",
        lambda example: f"{example.name}.png",
    )
    markdown = extension._gallery_index_md(examples)
    build_token = gallery.build_token(examples)

    assert "## Interactive workflows" in markdown
    assert ":link: ../user-guide/workflows/annotate-intervals" in markdown
    assert ":link: ../user-guide/workflows/select-genes" in markdown
    assert ":link: ../user-guide/workflows/pick-genes" in markdown
    assert ":link: ../user-guide/workflows/edit-sequence" in markdown
    assert markdown.rindex('class="gs-gallery"') < markdown.index(
        "## Interactive workflows"
    )
    assert markdown.count(":hidden:") == len(gallery.grouped_by_category(examples))
    assert "## Browse by Category" not in markdown
    assert ":caption: Differential analysis" in markdown
    assert "airway_ma_plot" in markdown
    assert "airway_volcano_plot" in markdown
    assert ":caption: Association plots" in markdown
    assert ":caption: Multi-track genome browsers" in markdown
    assert f"manhattan_plot.html?v={build_token}" in markdown
    assert f"manhattan_plot.png?v={build_token}" in markdown
    assert "Browse live charts and Python source, or try a notebook workflow." in (
        markdown
    )
    assert "[user guide](../user-guide/index.md)" in markdown
    assert 'class="gs-card__tags"' not in markdown
    assert markdown.count('class="gs-card__subtitle"') == len(examples)
    assert "RNA-seq volcano plot" in markdown
    assert "Variant association volcano plot" in markdown
    assert "Brush-linked Manhattan plot" in markdown
    for example in examples:
        assert f"\n{example.name}\n" in markdown
        title, subtitle = extension.GALLERY_CARD_LABELS[example.name]
        assert f'<span class="gs-card__title">{title}</span>' in markdown
        assert f'<span class="gs-card__subtitle">{subtitle}</span>' in markdown


def test_gallery_build_token_changes_with_example_content() -> None:
    gallery = _load_gallery()
    examples = gallery.collect_examples()
    original = gallery.build_token(examples)
    mutated = [
        gallery.Example(
            name=example.name,
            title=example.title,
            description=example.description,
            prose=example.prose,
            category=example.category,
            order=example.order,
            height=example.height,
            max_width=example.max_width,
            source=example.source + "\n# cache bust",
            spec=example.spec,
        )
        if example.name == examples[0].name
        else example
        for example in examples
    ]

    assert gallery.build_token(mutated) != original


def test_gallery_requires_png_thumbnails(tmp_path: Path) -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "manhattan_plot.py")

    gallery.THUMBS_DIR = tmp_path

    with pytest.raises(FileNotFoundError, match="Missing PNG thumbnail"):
        gallery.thumb_filename(example)


def test_gallery_generation_runs_during_sphinx_config_phase() -> None:
    extension = _load_gallery_extension()
    app = FakeSphinxApp()

    extension.setup(app)
    events = [args[0] for args in app.events]

    assert "config-inited" in events
    assert "builder-inited" not in events
    assert app.css_files == ["workflows.css"]


@pytest.fixture
def cached_gallery(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    gallery = _load_gallery()
    examples = tmp_path / "docs" / "examples"
    examples.mkdir(parents=True)
    source = "class Chart:\n    def to_dict(self):\n        return {'mark': 'point'}\nchart = Chart()\n"
    for name in ("first", "second"):
        (examples / f"{name}.py").write_text(source, encoding="utf-8")
    monkeypatch.setattr(gallery, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(gallery, "DOCS_DIR", tmp_path / "docs")
    monkeypatch.setattr(gallery, "EXAMPLES_DIR", examples)
    calls = []
    original = gallery._chart_from_example

    def tracked(path):
        calls.append(path.stem)
        return original(path)

    monkeypatch.setattr(gallery, "_chart_from_example", tracked)
    return gallery, tmp_path / "cache", calls


def test_gallery_cache_skips_unchanged_examples(cached_gallery) -> None:
    gallery, cache, calls = cached_gallery
    first = list(gallery.iter_prepared_examples(cache))
    assert calls == ["first", "second"]
    calls.clear()
    assert list(gallery.iter_prepared_examples(cache)) == first
    assert calls == []


@pytest.mark.parametrize("suffix", [".py", ".md"])
def test_gallery_cache_rebuilds_only_changed_example(cached_gallery, suffix) -> None:
    gallery, cache, calls = cached_gallery
    list(gallery.iter_prepared_examples(cache))
    path = gallery.EXAMPLES_DIR / f"first{suffix}"
    existing = path.read_text() if path.exists() else ""
    path.write_text(existing + "\n# Changed\n", encoding="utf-8")
    if suffix == ".py":
        path.write_text(path.read_text().replace("'point'", "'rect'"), encoding="utf-8")
    calls.clear()
    result = list(gallery.iter_prepared_examples(cache))
    assert calls == ["first"]
    assert "# Changed" in (
        result[0][0].source if suffix == ".py" else result[0][0].prose
    )
    if suffix == ".py":
        assert result[0][0].spec == {"mark": "rect"}


@pytest.mark.parametrize(
    "dependency",
    [
        "src/genome_spy/api.py",
        "src/genome_spy/datasets/data/table.csv",
        "uv.lock",
        "tools/docs_gallery.py",
    ],
)
def test_gallery_cache_invalidates_shared_dependencies(
    cached_gallery, dependency
) -> None:
    gallery, cache, calls = cached_gallery
    path = gallery.REPO_ROOT / dependency
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# Original\n", encoding="utf-8")
    list(gallery.iter_prepared_examples(cache))
    path.write_text("# Changed\n", encoding="utf-8")
    calls.clear()
    list(gallery.iter_prepared_examples(cache))
    assert calls == ["first", "second"]


def test_gallery_cache_tracks_local_imports(cached_gallery) -> None:
    gallery, cache, calls = cached_gallery
    path = gallery.EXAMPLES_DIR / "first.py"
    path.write_text(
        path.read_text() + "\nif False:\n    from docs.examples import _helper\n",
        encoding="utf-8",
    )
    helper = gallery.EXAMPLES_DIR / "_helper.py"
    helper.write_text("# Original\n", encoding="utf-8")
    list(gallery.iter_prepared_examples(cache))
    helper.write_text("# Changed\n", encoding="utf-8")
    calls.clear()
    list(gallery.iter_prepared_examples(cache))
    assert calls == ["first"]


def test_gallery_cache_recovers_from_corrupt_entry(cached_gallery) -> None:
    gallery, cache, calls = cached_gallery
    list(gallery.iter_prepared_examples(cache))
    (cache / "first.json").write_text("{", encoding="utf-8")
    calls.clear()
    assert len(list(gallery.iter_prepared_examples(cache))) == 2
    assert calls == ["first"]


def test_gallery_cache_preserves_arrow_buffers(cached_gallery, monkeypatch) -> None:
    gallery, cache, calls = cached_gallery
    payload = b"ARROW1-test"
    identifier = sha256(payload).hexdigest()
    original = gallery._chart_from_example

    def prepared(path):
        module, _ = original(path)
        return module, SimpleNamespace(
            _prepare_render=lambda: SimpleNamespace(
                spec={"data": {"url": f"arrow://{identifier}"}},
                buffers={identifier: payload},
            )
        )

    monkeypatch.setattr(gallery, "_chart_from_example", prepared)
    first = list(gallery.iter_prepared_examples(cache))
    calls.clear()
    second = list(gallery.iter_prepared_examples(cache))
    assert second == first
    assert calls == []
    assert second[0][1] == {identifier: payload}


def test_gallery_cache_handles_added_and_removed_examples(cached_gallery) -> None:
    gallery, cache, calls = cached_gallery
    list(gallery.iter_prepared_examples(cache))
    first = gallery.EXAMPLES_DIR / "first.py"
    (gallery.EXAMPLES_DIR / "third.py").write_text(first.read_text(), encoding="utf-8")
    first.unlink()
    calls.clear()
    examples = list(gallery.iter_prepared_examples(cache))
    assert calls == ["third"]
    assert [example.name for example, _ in examples] == ["second", "third"]


def test_gallery_writes_only_changed_content(tmp_path: Path, monkeypatch) -> None:
    extension = _load_gallery_extension()
    path = tmp_path / "page.md"
    extension._write(path, "Original")
    modified = path.stat().st_mtime_ns
    with monkeypatch.context() as patch:

        def unexpected_write(*args, **kwargs):
            pytest.fail("Unchanged content must not be written")

        patch.setattr(Path, "write_text", unexpected_write)
        extension._write(path, "Original")
    assert path.stat().st_mtime_ns == modified
    extension._write(path, "Changed")
    assert path.read_text() == "Changed"


def test_landing_page_refresh_reuses_prepared_examples() -> None:
    extension = _load_gallery_extension()
    app = type("App", (), {"_genomespy_examples": []})()
    env = type("Env", (), {"found_docs": {"index"}})()
    docnames = []
    extension._refresh_landing_page(app, env, docnames)
    assert docnames == ["index"]
    docnames.clear()
    extension._refresh_landing_page(app, env, docnames)
    assert docnames == []


def test_gallery_generation_removes_stale_build_outputs(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    extension = _load_gallery_extension()
    pages = tmp_path / "gallery-pages"
    specs = tmp_path / "specs"
    outdir = tmp_path / "html"
    doctreedir = tmp_path / "doctrees"
    stale_paths = [
        pages / "obsolete.md",
        specs / "obsolete.json",
        outdir / "gallery" / "obsolete.html",
        outdir / "_sources" / "gallery" / "obsolete.md.txt",
        outdir / "_static" / "specs" / "obsolete.json",
        outdir / "_static" / "gallery" / "obsolete.png",
        outdir / "_downloads" / "hash" / "obsolete.json",
        doctreedir / "gallery" / "obsolete.doctree",
    ]
    for path in stale_paths:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("stale", encoding="utf-8")

    monkeypatch.setattr(extension.core, "GALLERY_PAGES_DIR", pages)
    monkeypatch.setattr(extension.core, "SPECS_DIR", specs)
    monkeypatch.setattr(extension.core, "iter_prepared_examples", lambda **_: iter(()))
    app = type(
        "App",
        (),
        {
            "outdir": outdir,
            "doctreedir": doctreedir,
            "env": type("Env", (), {})(),
        },
    )()

    extension._generate(app)

    assert all(not path.exists() for path in stale_paths)


@pytest.mark.parametrize(
    ("name", "expected_rows"),
    [
        ("combined_laml_oncoplot", [5, 18, 23, 46, 200, 262, 265, 572, 645]),
    ],
)
def test_large_gallery_tables_are_external_arrow_assets(
    name, expected_rows, monkeypatch, tmp_path
) -> None:
    import json

    import pyarrow as pa

    from genome_spy.data_transformers import _data_slots

    gallery = _load_gallery()
    # Exercise the same preparation path as the docs build without its cache.
    monkeypatch.setattr(gallery, "EXAMPLES_DIR", tmp_path)
    (tmp_path / f"{name}.py").write_text(
        (EXAMPLES_DIR / f"{name}.py").read_text(), encoding="utf-8"
    )
    [(example, buffers)] = list(gallery.iter_prepared_examples())
    from genome_spy.datasets import load_dataset

    original = load_dataset(
        "tcga_laml_combined_oncoplot" if name == "combined_laml_oncoplot" else name
    )
    for payload in buffers.values():
        rows = pa.ipc.open_file(pa.BufferReader(payload)).read_all().to_pylist()
        [expected] = [
            table
            for table in original.values()
            if isinstance(table, list)
            and len(table) == len(rows)
            and isinstance(table[0], dict)
        ]
        # Arrow fills absent fields with null; supplied values must survive.
        for actual, row in zip(rows, expected, strict=True):
            assert all(actual[key] == value for key, value in row.items())
    assert (
        sorted(
            pa.ipc.open_file(pa.BufferReader(payload)).read_all().num_rows
            for payload in buffers.values()
        )
        == expected_rows
    )
    assert len(json.dumps(example.spec).encode()) < 50_000

    referenced = []
    for kind, value, _, _ in _data_slots(example.spec):
        if kind == "datasets":
            assert all(len(json.dumps(rows).encode()) < 1000 for rows in value.values())
        elif kind == "data":
            assert "values" not in value
            if "url" in value:
                assert value["format"] == {"type": "arrow"}
                referenced.append(value["url"].removeprefix("arrow://"))
    assert set(referenced) == set(buffers)
    assert len(referenced) > len(buffers)  # Repeated tracks reuse the same files.


def test_gallery_arrow_assets_are_rewritten_deduplicated_and_cleaned(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    extension = _load_gallery_extension()
    monkeypatch.setattr(extension.core, "ARROW_DIR", tmp_path / "arrow")
    payload = b"ARROW1-test"
    identifier = sha256(payload).hexdigest()

    assert extension._write_arrow_assets({identifier: payload}) == {identifier}
    (extension.core.ARROW_DIR / f"{identifier}.arrow").write_bytes(b"truncated")
    assert extension._write_arrow_assets({identifier: payload}) == {identifier}
    assert (extension.core.ARROW_DIR / f"{identifier}.arrow").read_bytes() == payload

    rewritten = extension._rewrite_arrow_urls(
        {"layer": [{"data": {"url": f"arrow://{identifier}"}}]}, {identifier}
    )
    assert rewritten["layer"][0]["data"]["url"] == (
        f"../../../_static/generated/arrow/{identifier}.arrow"
    )
    assert urljoin(
        "https://docs.example.test/gallery/oncoprint.html",
        "_static/specs/" + rewritten["layer"][0]["data"]["url"],
    ) == (f"https://docs.example.test/_static/generated/arrow/{identifier}.arrow")

    stale = extension.core.ARROW_DIR / f"{'b' * 64}.arrow"
    stale.write_bytes(b"stale")
    extension._remove_stale_arrow_assets({identifier})

    assert (extension.core.ARROW_DIR / f"{identifier}.arrow").exists()
    assert not stale.exists()


def test_gallery_generation_writes_prepared_arrow_assets(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    payload = b"ARROW1-test"
    identifier = sha256(payload).hexdigest()
    example = gallery.Example(
        name="arrow_example",
        title="Arrow example",
        description="",
        prose="",
        category="Basic charts and composition",
        order=1,
        height=200,
        max_width=None,
        source="chart = None",
        spec={
            "mark": "point",
            "data": {"url": f"arrow://{identifier}", "format": {"type": "arrow"}},
        },
    )

    monkeypatch.setattr(extension.core, "GALLERY_PAGES_DIR", tmp_path / "gallery")
    monkeypatch.setattr(extension.core, "SPECS_DIR", tmp_path / "specs")
    monkeypatch.setattr(extension.core, "ARROW_DIR", tmp_path / "arrow")
    monkeypatch.setattr(
        extension.core,
        "iter_prepared_examples",
        lambda: iter([(example, {identifier: payload})]),
    )
    monkeypatch.setattr(extension.core, "thumb_filename", lambda _: "thumb.png")

    extension._generate(type("App", (), {"env": type("Env", (), {})()})())

    spec = (extension.core.SPECS_DIR / "arrow_example.json").read_text(encoding="utf-8")
    assert f"../../../_static/generated/arrow/{identifier}.arrow" in spec
    assert (extension.core.ARROW_DIR / f"{identifier}.arrow").read_bytes() == payload


def test_gallery_detail_embed_uses_direct_container_sizing() -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    example = gallery.collect_example(EXAMPLES_DIR / "airway_volcano_plot.py")
    expected = gallery.build_token([example])
    markdown = extension._detail_md(example, "https://example.test/bundle.js")

    assert 'class="gs-doc-embed"' in markdown
    assert "import { embed } from 'https://example.test/bundle.js';" in markdown
    assert "await embed(c, spec, { bare: true });" in markdown
    assert f"airway_volcano_plot.json?v={expected}" in markdown
    assert "const spec = '../_static/specs/airway_volcano_plot.json" in markdown
    assert "Show generated specification</button>" in markdown
    assert "Hide generated specification" in markdown
    assert "loadedSpec = fetch(spec).then((response) =>" in markdown
    assert "JSON.stringify(await loadSpec(), null, 2)" in markdown
    assert "await copyText(text)" in markdown
    assert "navigator.clipboard && window.isSecureContext" in markdown
    assert "document.execCommand('copy')" in markdown
    assert "Copied to clipboard" in markdown
    assert 'class="gs-embed-copy"' in markdown
    assert 'class="gs-embed-copy-message"' in markdown
    assert 'aria-label="Copy specification"' in markdown
    assert 'class="gs-embed-spec-wrapper" hidden' in markdown
    assert "Playground" not in markdown
    assert markdown.index("```python") < markdown.index(
        "Show generated specification</button>"
    )
    assert "View the generated render spec" not in markdown
    assert "references assets hosted with these docs" not in markdown
    assert "Download the generated GenomeSpy spec" not in markdown
    assert "Loading chart" not in markdown
    assert "attachShadow" not in markdown
    assert "setInterval" not in markdown
    assert "style.opacity" not in markdown


def test_gallery_detail_includes_optional_companion_prose() -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    example = gallery.collect_example(EXAMPLES_DIR / "bam_read_alignments.py")
    markdown = extension._detail_md(example, "https://example.test/bundle.js")

    assert ":::{admonition} Data use and provenance" in markdown
    assert "## Data use and provenance" not in markdown
    assert "not for clinical" in markdown
    assert "interpretation, diagnostic decisions" in markdown
    assert "## What to notice" in markdown
    assert "## Python implementation" in markdown
    assert "official GenomeSpy example" in markdown
    assert markdown.index(":::{admonition} Data use and provenance") < markdown.index(
        "## Code"
    )


def test_gallery_build_token_changes_with_companion_prose() -> None:
    gallery = _load_gallery()
    example = gallery.collect_example(EXAMPLES_DIR / "bam_read_alignments.py")
    mutated = gallery.Example(
        name=example.name,
        title=example.title,
        description=example.description,
        prose=example.prose + "\nChanged prose.",
        category=example.category,
        order=example.order,
        height=example.height,
        max_width=example.max_width,
        source=example.source,
        spec=example.spec,
    )

    assert gallery.build_token([mutated]) != gallery.build_token([example])


def test_gallery_example_can_cap_embed_width() -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    example = gallery.collect_example(EXAMPLES_DIR / "manhattan_plot.py")
    markdown = extension._detail_md(example, "https://example.test/bundle.js")

    assert 'class="gs-doc-embed" style="height:500px;max-width:980px"' in markdown


def test_intrinsic_heatmap_gallery_height_follows_the_spec() -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    example = gallery.collect_example(EXAMPLES_DIR / "clustered_heatmap.py")
    markdown = extension._detail_md(example, "https://example.test/bundle.js")

    assert example.spec["spec"]["height"] == 480
    assert example.spec["surround"]["top"][0]["height"] == 96
    assert 'class="gs-doc-embed" style="height:auto;max-width:1100px"' in markdown


def test_clustered_heatmap_legend_selections_reach_expression_cells() -> None:
    from docs.examples.clustered_heatmap import chart

    spec = chart.to_dict()
    cells = spec["spec"]["layer"][0]
    assert cells["encoding"]["opacity"]["field"] == "legend_opacity"
    formula = next(
        t["expr"] for t in cells["transform"] if t.get("as") == "legend_opacity"
    )
    for name in ("lineages", "growth_patterns", "sample_origins"):
        assert {"name": name, "value": None} in spec["params"]
        assert f"selectionActive({name})" in formula
    metadata = next(t for t in cells["transform"] if t["type"] == "lookup")
    assert {"lineage", "growthPattern", "sampleOrigin"} <= set(metadata["values"])
    assert any(
        p.get("bind") == "legend" and p["select"]["type"] == "interval"
        for p in cells["params"]
    )


def test_minigallery_links_include_cache_busting_query(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    gallery = _load_gallery()
    extension = _load_gallery_extension()
    examples = gallery.collect_examples()
    expected = gallery.build_token(examples)
    monkeypatch.setattr(
        extension.core,
        "thumb_filename",
        lambda example: f"{example.name}.png",
    )
    directive = extension.GenomeSpyMiniGallery(
        "genomespy-minigallery",
        [],
        {},
        [],
        0,
        0,
        "",
        FakeState(examples),
        FakeStateMachine(),
    )

    nodes = directive.run()

    assert len(nodes) == 1
    assert f"gallery/manhattan_plot.html?v={expected}" in nodes[0].astext()
    assert f"_static/gallery/manhattan_plot.png?v={expected}" in nodes[0].astext()
    markup = nodes[0].astext()
    assert markup.count('class="preview"') == len(examples)
    assert markup.count('class="gs-showcase-track"') == (len(examples) + 5) // 6
    assert 'class="gs-showcase-controls" aria-label="Gallery pages" hidden' in markup
    assert 'class="gs-showcase-status" aria-live="polite"' in markup
    assert 'aria-label="Next examples"' not in markup
    for example in examples:
        assert markup.count(f'href="gallery/{example.name}.html?') == 1
        assert markup.count(f'data-example="{example.name}"') == 1
    first_group = markup.split('class="gs-showcase-track"')[1]
    featured = [
        "gff3_gene_annotations",
        "tcga_ov_gistic",
        "manhattan_plot",
        "airway_volcano_plot",
        "pik3ca_tcga_brca_lollipop",
        "multiple_sequence_alignment",
    ]
    positions = [first_group.index(f'data-example="{name}"') for name in featured]
    assert positions == sorted(positions)
    second_group = markup.split('class="gs-showcase-track"')[2]
    second_page = [
        "ascat_fitting",
        "rect_heatmap",
        "airway_ma_plot",
        "bigbed_ccre_track",
        "bam_read_alignments",
        "brush_linked_genome_tracks",
    ]
    positions = [second_group.index(f'data-example="{name}"') for name in second_page]
    assert positions == sorted(positions)
    third_group = markup.split('class="gs-showcase-track"')[3]
    third_page = [
        "combined_laml_oncoplot",
        "clinvar_variants",
        "dynseq_bqtl",
        "cytobands",
        "copy_number",
        "composing_genome_browser",
    ]
    positions = [third_group.index(f'data-example="{name}"') for name in third_page]
    assert positions == sorted(positions)
    for page, names in enumerate(
        [
            [
                "luad_oncoprint",
                "hcc1954_sv_cnv",
                "indexed_fasta_sequence",
                "link_mark",
                "genome_tracks",
                "needle_plot",
            ],
            [
                "p53_sequence_comparison",
                "oncoprint",
                "point_mark",
                "rainfall_plot",
                "ranged_rule",
                "ascat_copy_number",
            ],
            [
                "stacked_genome_browser",
                "sashimi_plot",
                "scrollable_viewport",
                "sequence_logo",
                "six_frame_translation",
                "refseq_scored_genes",
            ],
        ],
        start=4,
    ):
        group = markup.split('class="gs-showcase-track"')[page]
        positions = [group.index(f'data-example="{name}"') for name in names]
        assert positions == sorted(positions)
    assert 'href="gallery/index.html"' in markup
    assert 'aria-label="Featured examples"' in markup
    assert markup.count('class="preview__caption"') == len(examples)
    assert 'alt=""' in markup  # The caption already names each linked image.
    assert "Brush-linked Manhattan plot" in markup
    assert "Variant association volcano plot" in markup
    for example in examples:
        title, _subtitle = extension.GALLERY_CARD_LABELS[example.name]
        assert f'<span class="preview__title">{title}</span>' in markup
    assert 'class="gs-card__subtitle"' not in markup
    assert "HapMap · simulated association statistics" not in markup


class FakeSphinxApp:
    def __init__(self) -> None:
        self.events: list[tuple[str, object]] = []
        self.directives: list[tuple[str, object]] = []
        self.css_files: list[str] = []

    def connect(self, name: str, callback: object) -> None:
        self.events.append((name, callback))

    def add_directive(self, name: str, directive: object) -> None:
        self.directives.append((name, directive))

    def add_css_file(self, name: str) -> None:
        self.css_files.append(name)


class FakeState:
    def __init__(self, examples: list[object]) -> None:
        self.document = FakeDocument(examples)


class FakeDocument:
    def __init__(self, examples: list[object]) -> None:
        self.settings = FakeSettings(examples)


class FakeSettings:
    def __init__(self, examples: list[object]) -> None:
        self.env = FakeEnv(examples)


class FakeEnv:
    def __init__(self, examples: list[object]) -> None:
        self.genomespy_examples = examples


class FakeStateMachine:
    def __init__(self) -> None:
        self.reporter = object()


def test_stylesheet_gives_the_tooltip_an_explicit_text_color() -> None:
    """GenomeSpy paints the tooltip background but inherits its text color."""
    css = (REPO_ROOT / "docs" / "_static" / "genomespy.css").read_text(encoding="utf-8")

    rule = re.search(r"\.gs-tooltip \{([^}]*)\}", css)
    assert rule is not None, "no tooltip rule in the documentation stylesheet"
    assert re.search(r"color:\s*#", rule.group(1))


def test_stylesheet_makes_the_specification_panel_scrollable() -> None:
    css = (REPO_ROOT / "docs" / "_static" / "genomespy.css").read_text(encoding="utf-8")

    rule = re.search(r"\.gs-embed-spec \{([^}]*)\}", css)
    assert rule is not None, "no specification panel rule in the stylesheet"
    declarations = rule.group(1)
    assert "max-height:" in declarations
    assert "overflow-x: auto" in declarations
    assert "overflow-y: auto" in declarations
    assert "white-space: pre" in declarations

    copy_rule = re.search(r"\.gs-embed-copy \{([^}]*)\}", css)
    assert copy_rule is not None, "no specification copy-button rule"
    assert "position: absolute" in copy_rule.group(1)
    assert "right:" in copy_rule.group(1)


def test_epilogos_joins_pooled_background_to_viewport_state_counts() -> None:
    from docs.examples.chromhmm_epilogos import chart

    spec = chart.to_dict()
    assert spec["transform"][-1] == {"type": "publish", "dataset": "background"}
    tracks = spec["vconcat"][0]
    assert tracks["data"]["lazy"]["type"] == "bigbed"
    summary, profiles = tracks["vconcat"]
    coverage, lookup, *_, stack = summary["transform"]
    assert coverage["type"] == "categoricalCoverage"
    assert lookup["from"] == {"name": "background"}
    assert stack["field"] == "s1" and stack["offset"] == "diverging"
    assert profiles["encoding"]["y"]["scale"]["gapPositions"] == {
        "expr": "tissueBoundaries"
    }


def test_merfish_brushes_keep_published_selection_and_section_baseline() -> None:
    from docs.examples.mouse_brain_cell_atlas import chart

    scatter, summaries = chart.to_dict()["vconcat"]
    for panel in scatter["hconcat"]:
        predicates = panel["predicates"]["highlighted"]["and"]
        assert {p["param"] for p in predicates if p.get("project") == "source"} == {
            "expressionBrush",
            "tissueBrush",
        }
    selection = summaries["transform"][0]["transform"]
    assert selection[-1] == {"type": "publish", "dataset": "selectedCells"}
    assert selection[-2]["transform"][-1]["dataset"] == "selectedRegionCounts"
    subclasses, regions = summaries["hconcat"]
    assert subclasses["data"] == {"name": "selectedCells"}
    assert "data" not in regions
    assert regions["transform"][1]["default"] == 0


def test_sell_contact_annotations_inherit_contacts_instead_of_hic_tiles() -> None:
    from docs.examples.sell_promoter_enhancer import chart

    spec = chart.to_dict()
    contact_map, tracks = spec["vconcat"]
    tiles, contacts = contact_map["layer"]
    source = tiles["data"]["lazy"]
    assert source["type"] == "hic" and source["normalization"] == "KR"
    assert contact_map["projection"] == "triangle"
    assert tiles["layer"][0]["mark"] == "raster"
    assert tiles["layer"][1]["projection"] is None
    assert "data" not in contacts and "data" not in contact_map
    rows = spec["datasets"][spec["data"]["name"]]
    assert {row["label"] for row in rows} == {"SELL", "SELP-FIRRM", "SLC19A2-F5"}
    assert tracks["annotate"][0]["transform"][0]["fields"] == ["_anchors"]
    assert all(
        track["data"]["lazy"]["type"] == "bigwig" for track in tracks["vconcat"][:2]
    )
