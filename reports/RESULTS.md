# TombstoneIndexLab — measured local run

SQLite lexical-index logical deletion and row compaction. No filesystem erasure, backup deletion, embedding migration or privacy-unlearning guarantee.

## Results

```json
{
  "before_ids": [
    "a",
    "b"
  ],
  "after_tombstone_ids": [
    "b"
  ],
  "remaining_after_compaction": 2,
  "checks": [
    "Tombstone exclusion survives restart and compaction",
    "Deleted record excluded from query"
  ],
  "scope": "SQLite lexical-index logical deletion and row compaction. No filesystem erasure, backup deletion, embedding migration or privacy-unlearning guarantee."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
