"""Tests for Python-authored GenomeSpy expressions."""

from __future__ import annotations

import inspect

import pytest

import genome_spy as gs
from genome_spy.schema import ergonomics as generated_ergonomics
from genome_spy.schema.expressions import expr as generated_expr


def test_datum_builds_python_expression_with_altair_operators() -> None:
    expression = (gs.datum.score >= 10) & (gs.datum.kind == "PASS")

    assert str(expression) == "((datum.score >= 10) && (datum.kind === 'PASS'))"


def test_datum_supports_nested_and_special_field_access() -> None:
    expression = gs.datum.INFO.SVTYPE[0] == gs.datum["mate.chrom"]

    assert str(expression) == "(datum.INFO.SVTYPE[0] === datum['mate.chrom'])"


def test_datum_remains_generated_constant_channel_helper() -> None:
    assert gs.datum is generated_ergonomics.datum
    assert {"axis", "condition", "scale", "type"} <= set(
        inspect.signature(gs.datum).parameters
    )
    assert gs.datum(0, type="quantitative").to_dict() == {
        "datum": 0,
        "type": "quantitative",
    }


def test_generated_expr_namespace_builds_functions_and_conditionals() -> None:
    expression = gs.expr.if_(
        gs.datum.n_minor == 0,
        "LOH",
        gs.expr.upper(gs.datum.status),
    )

    assert gs.expr is generated_expr
    assert str(expression) == ("if((datum.n_minor === 0),'LOH',upper(datum.status))")
    assert str(gs.expr.slice(gs.datum.sequence, 1, 3)) == "slice(datum.sequence,1,3)"


def test_generated_expr_namespace_covers_upstream_functions() -> None:
    assert str(gs.expr.sqrt(gs.datum.score)) == "sqrt(datum.score)"
    assert str(gs.expr.max(1, gs.datum.score, 10)) == "max(1,datum.score,10)"
    assert str(gs.expr.slice(gs.datum.sequence, 1)) == "slice(datum.sequence,1)"
    assert str(gs.expr.mapHasKey(gs.datum.values, "key")) == (
        "mapHasKey(datum.values,'key')"
    )
    assert str(gs.expr.zoomLevel()) == "zoomLevel()"
    assert str(gs.expr.zoomLevel("x")) == "zoomLevel('x')"


def test_generated_bed_color_accepts_omitted_fallback() -> None:
    assert gs.expr.bedColor(gs.datum.itemRgb).to_dict() == "bedColor(datum.itemRgb)"
    assert gs.expr.bedColor(gs.datum.itemRgb, "gray").to_dict() == (
        "bedColor(datum.itemRgb,'gray')"
    )


def test_expression_values_serialize_as_javascript_literals() -> None:
    assert str(gs.expr.center([True, None, gs.datum.score])) == (
        "center([true,null,datum.score])"
    )
    assert str(gs.expr.mapHasKey({"selected": False}, "selected")) == (
        "mapHasKey({'selected':false},'selected')"
    )
    assert str(gs.expr.max(float("nan"), float("inf"), float("-inf"))) == (
        "max(NaN,Infinity,-Infinity)"
    )


def test_generated_expression_parameters_follow_upstream_names() -> None:
    parameters = inspect.signature(gs.expr.if_).parameters

    assert tuple(parameters) == ("test", "thenValue", "elseValue")
    assert all(
        parameter.kind is inspect.Parameter.POSITIONAL_ONLY
        for parameter in parameters.values()
    )


def test_expr_call_still_builds_expression_reference() -> None:
    assert gs.expr(gs.datum.amount * 2).to_dict() == {"expr": "(datum.amount * 2)"}
    assert gs.expr("datum.amount * 2").to_dict() == {"expr": "datum.amount * 2"}


@pytest.mark.parametrize("container", [list, tuple])
def test_expr_arrays_preserve_parameters_and_literal_values(container: type) -> None:
    limit = gs.param("limit", value=10)
    values = container([limit, gs.datum.x + 1, "limit", True, None, [False, "a'b"]])

    assert gs.expr(values).to_dict() == {
        "expr": "[limit,(datum.x + 1),'limit',true,null,[false,\"a'b\"]]"
    }


def test_expr_empty_array() -> None:
    assert gs.expr([]).to_dict() == {"expr": "[]"}


def test_displacement_extent_accepts_python_array_expression() -> None:
    length = gs.param("proteinLength", value=1049)
    pixels = gs.param("pixelsPerResidue", value=1)
    chart = (
        gs.Chart([{"position": 1}])
        .mark_point()
        .add_params(length, pixels)
        .transform_displace1d(
            pos="position",
            length=18,
            extent=gs.expr([0.5, length + 0.5 - 25 / gs.expr.max(1, pixels)]),
        )
    )

    assert chart.to_dict()["transform"][0]["extent"] == {
        "expr": "[0.5,((proteinLength + 0.5) - (25 / max(1,pixelsPerResidue)))]"
    }


def test_generated_transforms_accept_and_normalize_expressions() -> None:
    spec = (
        gs.Chart([{"x": 1}])
        .transform_calculate(y=2 * gs.expr.sin(gs.datum.x))
        .transform_filter(gs.datum.x > 0)
        .mark_point()
        .encode(x="x:Q", y="y:Q")
        .to_dict()
    )

    assert spec["transform"] == [
        {"type": "formula", "as": "y", "expr": "(2 * sin(datum.x))"},
        {"type": "filter", "expr": "(datum.x > 0)"},
    ]
    assert all(
        type(transform["expr"]) is str  # noqa: E721
        for transform in spec["transform"]
    )


def test_python_boolean_operators_fail_with_actionable_message() -> None:
    with pytest.raises(TypeError, match="use &, \\|, and ~"):
        bool(gs.datum.x > 0)
