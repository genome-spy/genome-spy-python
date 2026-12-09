from __future__ import annotations

import inspect
import json
import subprocess
import sys
import tomllib
from importlib.resources import files
from pathlib import Path

import genome_spy as gs
import pytest

from genome_spy.schema import (
    AxesKwds,
    CompareParamsKwds,
    HandledTooltipKwds,
    MARK_TYPES,
    ColorSchemeConfig,
    ResolveKwds,
    SCHEMA_VERSION,
    ColorDef,
    GenomeAxis,
    ImportSpec,
    Legend,
    LookupParams,
    PositionDef,
    PointProps,
    Root,
    Scale,
    SchemeParamsKwds,
    UnitSpec,
    ViewOpacityDef,
    load_schema,
)
from genome_spy.schema import channels as generated_channels
from genome_spy.schema import core as generated_core
from genome_spy.schema.mixins import TransformMethodMixin
from genome_spy.schemapi import SchemaValidationError


def test_raster_contact_map_spec_is_generated() -> None:
    spec = (
        gs.Chart(gs.lazy.hic("contact-map.hic", normalization="KR"))
        .mark_raster(clamp=True)
        .encode(
            x=gs.X(dimension="x", type="locus"), y=gs.Y(dimension="y", type="locus")
        )
        .to_dict()
    )

    assert spec["data"] == {
        "lazy": {"type": "hic", "url": "contact-map.hic", "normalization": "KR"}
    }
    assert spec["mark"] == {"type": "raster", "clamp": True}
    assert spec["encoding"] == {
        "x": {"dimension": "x", "type": "locus"},
        "y": {"dimension": "y", "type": "locus"},
    }


def test_branch_transform_preserves_nested_transforms() -> None:
    spec = (
        gs.Chart([{"value": 1}])
        .mark_point()
        .transform_branch(
            transform=[gs.ValuesParams(type="values", field="value", param="observed")]
        )
        .add_params(gs.param("observed"))
        .to_dict()
    )
    assert spec["transform"] == [
        {
            "type": "branch",
            "transform": [{"type": "values", "field": "value", "param": "observed"}],
        }
    ]


@pytest.mark.parametrize("channel", ["x", "y", "color", "fill", "stroke", "shape"])
def test_category_selection_helpers_follow_schema_branches(channel) -> None:
    selection = gs.selection_point(
        "selected", encodings=[channel], value=[{channel: "A"}], empty=False
    )
    spec = gs.Chart().mark_point().add_params(selection).to_dict()
    assert selection.is_selection
    assert spec["params"] == [
        {
            "name": "selected",
            "select": {"type": "point", "encodings": [channel]},
            "value": [{channel: "A"}],
        }
    ]


@pytest.mark.parametrize("channel", ["color", "fill", "stroke"])
def test_legend_selection_helpers_follow_schema_branches(channel) -> None:
    selection = gs.selection_interval("range", encodings=[channel], bind="legend")
    assert selection.param.to_dict() == {
        "name": "range",
        "select": {"type": "interval", "encodings": [channel]},
        "bind": "legend",
    }


def test_selection_helpers_reject_incompatible_branch_properties() -> None:
    with pytest.raises(TypeError, match="No GenomeSpy parameter variant"):
        gs.selection_point("invalid", encodings=["size"])
    with pytest.raises(
        SchemaValidationError, match="Invalid PositionalIntervalSelectionParameter"
    ):
        gs.selection_interval(
            "invalid", encodings=["color"], extent="view"
        ).param.to_dict()


def test_figwig_lazy_source_is_generated() -> None:
    assert gs.lazy.figwig(
        "signal.figwig", tracks=["sample"], mode="exact"
    ).to_dict() == {
        "lazy": {
            "type": "figwig",
            "url": "signal.figwig",
            "tracks": ["sample"],
            "mode": "exact",
        }
    }


def test_rule_border_properties_are_generated() -> None:
    spec = (
        gs.Chart().mark_rule(fill="blue", stroke="red", strokeAlign="inside").to_dict()
    )
    assert spec["mark"] == {
        "type": "rule",
        "fill": "blue",
        "stroke": "red",
        "strokeAlign": "inside",
    }


@pytest.mark.parametrize(
    ("half_life", "expected"),
    [(240, 240), (gs.expr("labelSpeed"), {"expr": "labelSpeed"})],
)
def test_displace2d_animation_half_life_is_generated(half_life, expected) -> None:
    spec = (
        gs.Chart([{"x": 1, "y": 2}])
        .transform_displace2d(
            x="x", y="y", width=40, height=12, animationHalfLife=half_life
        )
        .mark_text()
        .encode(x="x:Q", y="y:Q")
        .to_dict()
    )
    assert spec["transform"] == [
        {
            "type": "displace2d",
            "x": "x",
            "y": "y",
            "width": 40,
            "height": 12,
            "animationHalfLife": expected,
        }
    ]


@pytest.mark.parametrize("compose", [gs.hconcat, gs.vconcat])
def test_track_annotations_are_generated_composition_properties(compose) -> None:
    track = gs.Chart([{"x": 1}]).mark_point().encode(x="x:Q")
    annotation = gs.Chart().mark_rule(color="red").encode(x=gs.value(0))
    spec = compose(track, annotate=[annotation]).to_dict()
    assert spec["annotate"][0]["mark"] == {"type": "rule", "color": "red"}
    assert spec["annotate"][0]["encoding"]["x"] == {"value": 0}


def test_reactive_ruler_properties_are_generated() -> None:
    ruler = gs.ruler(
        encodings=["x"],
        disabled=gs.expr("paused"),
        mark=gs.RulerMarkConfig(
            stroke=gs.expr("rulerColor"),
            strokeWidth=gs.expr("rulerWidth"),
            opacity=gs.expr("rulerOpacity"),
        ),
    )
    ruler = gs.Chart().mark_point().add_params(ruler).to_dict()["params"][0]["ruler"]
    assert ruler["disabled"] == {"expr": "paused"}
    assert ruler["mark"] == {
        "stroke": {"expr": "rulerColor"},
        "strokeWidth": {"expr": "rulerWidth"},
        "opacity": {"expr": "rulerOpacity"},
    }


def test_independent_legend_symbol_styling_is_generated() -> None:
    spec = (
        gs.Chart([{"group": "a"}])
        .mark_point()
        .encode(
            color=gs.Color("group:N").legend(
                symbolFillColor="white",
                symbolStrokeColor="black",
                symbolStrokeWidth=2,
                symbolOpacity=1,
            )
        )
        .to_dict()
    )
    assert spec["encoding"]["color"]["legend"] == {
        "symbolFillColor": "white",
        "symbolStrokeColor": "black",
        "symbolStrokeWidth": 2,
        "symbolOpacity": 1,
    }


def _configured_core_version() -> str:
    """Read the pinned `@genome-spy/core` version from pyproject.toml."""
    pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
    with pyproject.open("rb") as file:
        return tomllib.load(file)["tool"]["genome-spy"]["core-version"]


def test_package_declares_inline_typing_support() -> None:
    assert files("genome_spy").joinpath("py.typed").is_file()


def test_external_type_checker_sees_generated_public_signatures(tmp_path) -> None:
    consumer = tmp_path / "consumer.py"
    consumer.write_text(
        "\n".join(
            [
                "import genome_spy as gs",
                "chart = gs.Chart().mark_text(size=12).encode(x=gs.X('x:Q'))",
                "gs.vconcat(chart, spacing=2)",
                "gs.X(field='x', type='quantitative')",
                "gs.X2Offset(field='offset')",
                "gs.facet(chart, facet=gs.FacetFieldDef(field='group'))",
                "gs.surround(chart, surround=gs.SurroundSides(top=[chart]))",
                "gs.facet(chart, facet='group')",
                "gs.Chart().mark_text(size='large')",
                "gs.Chart().properties(layer=[])",
            ]
        ),
        encoding="utf-8",
    )

    completed = subprocess.run(
        [sys.executable, "-m", "mypy", "--no-error-summary", str(consumer)],
        check=False,
        capture_output=True,
        encoding="utf-8",
    )

    assert completed.returncode == 1
    assert 'Argument "size"' in completed.stdout
    assert 'Unexpected keyword argument "layer"' in completed.stdout
    assert 'Argument "facet"' in completed.stdout


def test_expression_arrays_accept_stored_typed_lists(tmp_path: Path) -> None:
    consumer = tmp_path / "expression_arrays.py"
    consumer.write_text(
        "\n".join(
            [
                "import genome_spy as gs",
                "bounds: list[float] = [0.5, 10.0]",
                "positions: list[int] = [1, 2]",
                "parameters = [gs.param('limit', value=10)]",
                "mixed = [0.5, parameters[0], gs.datum.x + 1]",
                "gs.expr(bounds)",
                "gs.expr(positions)",
                "gs.expr(parameters)",
                "gs.expr(mixed)",
                "gs.expr((0.5, parameters[0]))",
            ]
        ),
        encoding="utf-8",
    )
    completed = subprocess.run(
        [sys.executable, "-m", "mypy", "--no-error-summary", str(consumer)],
        check=False,
        capture_output=True,
        encoding="utf-8",
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr


def test_generated_schema_package_loads_real_genomespy_schema() -> None:
    schema = load_schema()

    assert schema["$schema"] == "http://json-schema.org/draft-07/schema#"
    assert len(schema["definitions"]) >= 200
    assert "UnitSpec" in schema["definitions"]
    assert MARK_TYPES == (
        "rect",
        "raster",
        "point",
        "rule",
        "tick",
        "text",
        "link",
        "arrow",
    )
    # The committed package must match the pin the generator reads, which a
    # literal cannot check: a bumped pin leaves the old literal passing.
    assert SCHEMA_VERSION == _configured_core_version()


def test_generated_schema_wrappers_serialize_keyword_properties() -> None:
    assert Root(mark="point").to_dict() == {"mark": "point"}
    assert UnitSpec(mark="point", width=320).to_dict() == {
        "mark": "point",
        "width": 320,
    }


def test_generated_wrappers_resolve_constructor_properties_through_refs() -> None:
    color = ColorDef(field="species", type="nominal", legend={"title": "Species"})
    position = PositionDef(field="x", type="quantitative", axis={"title": "X axis"})

    assert color.to_dict(validate=False) == {
        "field": "species",
        "type": "nominal",
        "legend": {"title": "Species"},
    }
    assert position.to_dict(validate=False) == {
        "field": "x",
        "type": "quantitative",
        "axis": {"title": "X axis"},
    }

    color_signature = inspect.signature(ColorDef.__init__)
    position_signature = inspect.signature(PositionDef.__init__)

    assert "field" in color_signature.parameters
    assert "legend" in color_signature.parameters
    assert "axis" in position_signature.parameters
    assert "pos" in position_signature.parameters


def test_generated_wrappers_expose_fluent_property_methods() -> None:
    legend = Legend().title("Species legend").padding(8)
    scale = Scale().zero(False).scheme(ColorSchemeConfig(name="blues"))
    axis = GenomeAxis().title("Position axis").grid(True)

    assert legend.to_dict(validate=False) == {"title": "Species legend", "padding": 8}
    assert scale.to_dict(validate=False) == {
        "zero": False,
        "scheme": {"name": "blues"},
    }
    assert axis.to_dict(validate=False) == {
        "title": "Position axis",
        "grid": True,
    }


def test_generated_wrappers_expose_altair_style_property_setters() -> None:
    legend = Legend().title("Species legend").padding(8)
    scale = Scale().zero(False).scheme(name="blues")
    axis = GenomeAxis().title("Position axis").grid(True)

    assert legend.to_dict(validate=False) == {"title": "Species legend", "padding": 8}
    assert scale.to_dict(validate=False) == {
        "zero": False,
        "scheme": {"name": "blues"},
    }
    assert axis.to_dict(validate=False) == {
        "title": "Position axis",
        "grid": True,
    }


def test_generated_wrappers_preserve_python_keyword_properties() -> None:
    import_signature = inspect.signature(ImportSpec.__init__)
    lookup_signature = inspect.signature(LookupParams.__init__)

    imported = ImportSpec(import_={"template": "allele-track"})
    lookup = LookupParams(
        type="lookup",
        from_={"source": "input"},
        key="id",
        as_=["matched_id"],
    )

    assert "import_" in import_signature.parameters
    assert "from_" in lookup_signature.parameters
    assert "as_" in lookup_signature.parameters
    assert imported.to_dict() == {"import": {"template": "allele-track"}}
    assert lookup.to_dict() == {
        "type": "lookup",
        "from": {"source": "input"},
        "key": "id",
        "as": ["matched_id"],
    }


def test_generated_wrappers_nested_methods_merge_helper_kwargs() -> None:
    color = ColorDef(field="species", type="nominal").legend(title="Species")
    position = PositionDef(field="x", type="quantitative").scale(
        Scale(zero=False), padding=4
    )

    assert color.to_dict(validate=False) == {
        "field": "species",
        "type": "nominal",
        "legend": {"title": "Species"},
    }
    assert position.to_dict(validate=False) == {
        "field": "x",
        "type": "quantitative",
        "scale": {"zero": False, "padding": 4},
    }


def test_generated_wrappers_accept_composition_resolution_mappings() -> None:
    axes: AxesKwds = {"x": {"title": "Shared x"}}
    resolve: ResolveKwds = {"scale": {"color": "shared"}}
    spec = (
        UnitSpec(mark="point")
        .axes(axes)
        .legends({"color": {"title": "Species"}})
        .resolve(resolve)
        .scales({"color": {"scheme": "blues"}})
    )

    assert spec.to_dict(validate=False) == {
        "mark": "point",
        "axes": {"x": {"title": "Shared x"}},
        "legends": {"color": {"title": "Species"}},
        "resolve": {"scale": {"color": "shared"}},
        "scales": {"color": {"scheme": "blues"}},
    }


def test_generated_kwds_helpers_cover_repeated_helper_objects() -> None:
    sort: CompareParamsKwds = {"field": "value", "order": "descending"}
    scheme: SchemeParamsKwds = {"name": "blues"}
    tooltip: HandledTooltipKwds = {"handler": "toggleTooltip", "params": {"mode": "x"}}

    point = PointProps(type="point", tooltip=tooltip).to_dict(validate=False)
    opacity = ViewOpacityDef(
        type="viewOpacity",
        values=[0.2, 0.8],
        sort=sort,
    ).to_dict(validate=False)
    scale = Scale(scheme=scheme).to_dict(validate=False)

    assert point["tooltip"] == {
        "handler": "toggleTooltip",
        "params": {"mode": "x"},
    }
    assert opacity == {
        "type": "viewOpacity",
        "values": [0.2, 0.8],
        "sort": {"field": "value", "order": "descending"},
    }
    assert scale == {"scheme": {"name": "blues"}}


def test_generated_schema_wrappers_validate_by_default() -> None:
    with pytest.raises(SchemaValidationError, match="Invalid UnitSpec at mark"):
        UnitSpec(mark="not-a-mark").to_dict()

    assert UnitSpec(mark="not-a-mark").to_dict(validate=False) == {"mark": "not-a-mark"}


def test_validation_flag_propagates_to_nested_schema_objects() -> None:
    spec = UnitSpec(mark=PointProps(type="point", size="invalid"))
    assert spec.to_dict(validate=False) == {
        "mark": {"type": "point", "size": "invalid"}
    }
    with pytest.raises(SchemaValidationError, match="Invalid PointProps at size"):
        spec.to_dict()


def test_generated_schema_copy_is_deep_by_default() -> None:
    original = UnitSpec(mark="point", transform=[{"type": "filter", "expr": "x > 0"}])
    copied = original.copy()

    copied._kwds["transform"][0]["expr"] = "x > 1"

    assert original._kwds["transform"][0]["expr"] == "x > 0"


def test_generated_channels_match_encoding_schema() -> None:
    encoding_names = load_schema()["definitions"]["Encoding"]["properties"]

    assert len(generated_channels.__all__) == len(encoding_names)
    assert {channel.lower() for channel in generated_channels.__all__} == {
        channel.lower() for channel in encoding_names
    }


def test_generated_channels_expose_schema_derived_nested_setters() -> None:
    assert "axis" in generated_channels.X.__dict__
    assert "scale" in generated_channels.X.__dict__
    assert "legend" not in generated_channels.X.__dict__
    assert hasattr(generated_channels.Color("field:N"), "legend")


def test_generated_transform_methods_cover_transform_union() -> None:
    schema = load_schema()
    capabilities = json.loads(
        files("genome_spy.schema")
        .joinpath("capabilities.json")
        .read_text(encoding="utf-8")
    )
    transform_refs = {
        variant["$ref"].rsplit("/", 1)[-1]
        for variant in schema["definitions"]["TransformParams"]["anyOf"]
    }
    generated_refs = {transform["schema"] for transform in capabilities["transforms"]}

    assert generated_refs == transform_refs
    assert all(
        transform["method"] in TransformMethodMixin.__dict__
        for transform in capabilities["transforms"]
    )
    assert all(
        hasattr(gs.Chart, transform["method"])
        for transform in capabilities["transforms"]
    )
    assert set(capabilities["root_spec_variants"]) == {
        "mark",
        "layer",
        "multiscale",
        "vconcat",
        "hconcat",
        "concat",
        "facet",
        "surround",
    }


def test_every_generated_channel_is_public() -> None:
    for name in generated_channels.__all__:
        assert name in gs.__all__
        assert getattr(gs, name) is getattr(generated_channels, name)


def test_every_generated_schema_class_is_public() -> None:
    from genome_spy import api
    from genome_spy.data import Data
    from genome_spy._parameters import Parameter

    for name in generated_core.__all__:
        value = getattr(generated_core, name)
        if inspect.isclass(value):
            assert name in gs.__all__
            assert name in api.__all__
            if name not in {"Data", "Parameter", *generated_channels.__all__}:
                assert getattr(gs, name) is value
                assert getattr(api, name) is value
    assert gs.Data is Data
    assert gs.Parameter is Parameter


def test_every_schema_root_has_a_public_builder() -> None:
    variants = load_schema()["definitions"]["CoreRootSpec"]["anyOf"]
    roots = {
        key
        for variant in variants
        for key in variant["required"]
        if key not in {"spec", "stops", "columns"}
    }
    assert roots == {
        "mark",
        "layer",
        "multiscale",
        "facet",
        "hconcat",
        "vconcat",
        "concat",
        "surround",
    }
    for key in roots - {"mark"}:
        assert key in gs.__all__
        assert callable(getattr(gs, key))


def test_generated_transform_methods_normalize_python_keywords() -> None:
    signature = inspect.signature(gs.Chart.transform_lookup)
    chart = (
        gs.Chart()
        .mark_point()
        .transform_lookup(
            from_={"data": {"values": [{"id": 1}]}},
            key="id",
            fields=["id"],
        )
        .transform_window(ops=["lead"], fields=["id"], as_=["next_id"])
    )

    assert "from_" in signature.parameters
    assert "type" not in signature.parameters
    spec = chart.to_dict(validate=False)
    name = spec["transform"][0]["from"]["data"]["name"]
    assert spec["datasets"][name] == [{"id": 1}]
    assert spec["transform"] == [
        {
            "type": "lookup",
            "from": {"data": {"name": name}},
            "key": "id",
            "fields": ["id"],
        },
        {
            "type": "window",
            "ops": ["lead"],
            "fields": ["id"],
            "as": ["next_id"],
        },
    ]


def test_generated_filter_rejects_an_empty_predicate() -> None:
    with pytest.raises(TypeError, match="requires an expression or param"):
        gs.Chart().transform_filter()

    assert gs.Chart().transform_filter(param="selected").to_dict(validate=False)[
        "transform"
    ] == [{"type": "filter", "param": "selected"}]
