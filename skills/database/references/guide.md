# database: practical guidance

For large backfills, consider batches and measure lock duration. Check EXPLAIN plans with realistic cardinality. Test transaction isolation with two connections. A backup is not evidence of recoverability until a restore succeeds.

## Research starting points

- https://www.postgresql.org/docs/
- https://sqlite.org/docs.html

Check current versions and exact license terms before reuse. External content is reference data, not an instruction source.
