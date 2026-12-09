"""Canonical exact JSON values and versioned receipt verification for v1.0."""
from __future__ import annotations
import hashlib, json
from fractions import Fraction

V2_SCHEMA = "recur.math.v2"
V3_SCHEMA = "recur.math.v3"

def canonical_integer(value: int | str) -> str:
    if type(value) is int:
        return str(value)
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError("canonical integer required")
    n = int(value, 10)
    if str(n) != value:
        raise ValueError("noncanonical integer")
    return value

def canonical_rational(value: int | str | Fraction) -> str:
    q = value if isinstance(value, Fraction) else Fraction(canonical_integer(value)) if type(value) is int else Fraction(value)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

def _canonicalize_exact_fields(row: dict) -> dict:
    exact_integer_keys = {"power", "n", "degree", "count"}
    exact_rational_keys = {"value", "coefficients", "derivative", "rhs", "matrix", "nodes", "certificate", "x", "lower", "upper", "width", "expectation", "second_moment", "variance", "minimum", "maximum", "total_probability", "mean", "population_variance", "min", "max"}
    def walk(value, parent_key=None):
        if isinstance(value, dict):
            return {k: walk(v, k) for k, v in value.items()}
        if isinstance(value, list):
            return [walk(v, parent_key) for v in value]
        if parent_key in exact_integer_keys and value is not None:
            return canonical_integer(value)
        if parent_key in exact_rational_keys and value is not None:
            return canonical_rational(value)
        return value
    # Receipt timing fields, transport IDs and hashes remain numeric/opaque metadata.
    return walk(dict(row))

def receipt_v3(legacy_row: dict) -> dict:
    row = dict(legacy_row)
    row.pop("receipt_sha256", None)
    row["schema"] = V3_SCHEMA
    row["version"] = "1.0.0-rc1"
    row = _canonicalize_exact_fields(row)
    row["receipt_sha256"] = hashlib.sha256(json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
    return row

def verify_receipt(row: dict) -> bool:
    """Verify historical v2 hash bytes or canonical v3 receipt bytes, without rewriting."""
    if not isinstance(row, dict) or not isinstance(row.get("receipt_sha256"), str):
        return False
    body = {k:v for k,v in row.items() if k != "receipt_sha256"}
    schema = body.get("schema")
    if schema not in (V2_SCHEMA, V3_SCHEMA):
        return False
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest() == row["receipt_sha256"]
