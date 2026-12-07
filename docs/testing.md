# Test toolkit

See the [framework guarantees](framework-guarantees.md) for the full
verification scope and the checks reproduced by this toolbox.

The test cases create isolated temporary directories. Run the full suite from
the repository root.

```sh
uv run --locked python -m unittest discover -s tests -v
```

To focus on one behavior, use the test name as a filter.

```sh
uv run --locked python -m unittest discover -s tests -v -k duplicate_key
uv run --locked python -m unittest discover -s tests -v -k existing_output
```

To try another synthetic input, save a CSV with the same header as
`fixtures/measurements.csv`, then run the CLI with a new output path.

```sh
uv run --locked python sandbox.py --source fixtures/measurements.csv --output output/demo-2
```

In this fixture, the key is the pair of machine ID and timestamp. A row with a
missing key is retained in the rejected Parquet file. A repeated complete key
stops the run before Gold. Use the manifest and the files in the output directory
to verify each outcome.
