# ADR-001: Use Pandas Testing Assertions for Dataset Reproducibility

- Status: Accepted
- Date: 2026-12-15

## Context

The training tests verify that repeated calls to the dataset-loading
function produce identical train/test splits.

The returned features are Pandas DataFrames, while the target values
are Pandas Series. These objects require appropriate equality checks
in tests.

## Decision

Use `pandas.testing.assert_frame_equal()` for DataFrames and
`pandas.testing.assert_series_equal()` for Series.

This provides structured comparisons of values and relevant
Pandas metadata, including indexes and data types.

## Consequences

- Dataset reproducibility tests use assertions designed for Pandas objects.
- Test failures provide more useful information about differences.
- The tests verify more than whether two objects have the same length.

## Implementation

The decision is implemented in:

- `tests/test_training.py`
- `test_dataset_split_is_reproducible()`
