\# Design Decisions and Assumptions



\## Tools

\- Python for backup, rollback and recovery.

\- SHA-256 for integrity verification.

\- JSON for backup metadata.

\- CSV for practice data and validation results.



\## Main Decisions

1\. Preserve the Task 3 cost worksheet as the baseline.

2\. Use timestamped backup filenames.

3\. Store checksums in JSON manifests.

4\. Verify backup integrity before restoration.

5\. Use synthetic corruption to test failure detection.

6\. Keep all operations local.



\## Limitations

\- No real cloud provider integration.

\- No remote backup storage.

\- No automatic backup scheduling.

\- No production recovery guarantees.

\- The backup and baseline are stored on the same local machine.

