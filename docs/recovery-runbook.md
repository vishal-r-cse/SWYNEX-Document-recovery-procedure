

\# SWYNEX Cloud Computing Internship – Task 4



\# Recovery Runbook: Document Recovery Procedure



\## 1. Project Overview



This project demonstrates backup, rollback, and recovery procedures using a fictional cloud deployment practice dataset.



All operations are performed locally. No production cloud services or real customer data are used.



\## 2. Project Inputs



\- Original input: data/original/practice-data.csv

\- Baseline input: data/baseline/task3-cost-worksheet.csv

\- Backup directory: data/backup/

\- Recovered output: data/recovered/



The baseline was copied from the approved Task 3 output.



\## 3. Backup Procedure



Purpose: Create a timestamped backup of the cost worksheet.



Command:



python src/backup.py



Procedure:

1\. Check that the baseline file exists.

2\. Create a timestamped CSV backup.

3\. Calculate the SHA-256 checksum.

4\. Compare the source and backup checksums.

5\. Save backup metadata in a JSON manifest.



Success condition: Backup integrity is VERIFIED.



\## 4. Rollback Procedure



Purpose: Restore the baseline from a verified backup.



Command:



python src/rollback.py



Procedure:

1\. Locate the latest backup manifest.

2\. Locate the corresponding backup file.

3\. Verify its SHA-256 checksum.

4\. Restore the backup to the baseline directory.

5\. Verify the restored file checksum.



Success condition: Restored baseline checksum matches the backup checksum.



\## 5. Recovery Procedure



Purpose: Recover a missing or unavailable baseline file.



Command:



python src/recovery.py



Procedure:

1\. Read the latest backup manifest.

2\. Locate the backup file.

3\. Verify backup integrity.

4\. Copy the backup to the recovered directory.

5\. Verify the recovered file checksum.



The recovered file is saved as:



data/recovered/recovered-cost-worksheet.csv



To restore the baseline after recovery:



Copy-Item data/recovered/recovered-cost-worksheet.csv data/baseline/task3-cost-worksheet.csv



Success condition: The recovered file passes SHA-256 verification.



\## 6. Recovery Validation Tests



| Test | Expected result |

|---|---|

| T01 Normal backup and recovery | Matching checksums |

| T02 Missing baseline file | Baseline restored |

| T03 Corrupted backup file | Checksum mismatch detected and rejected |



Validation command:



python src/validate\_recovery.py



Observed result:

\- T01: PASS

\- T02: PASS

\- T03: PASS



Total tests: 3

Passed: 3

Failed: 0



Detailed results are available in validation/validation-results.csv.



\## 7. Recovery Safety Measures



\- Verify checksums before restoring files.

\- Never overwrite a baseline with an unverified backup.

\- Keep original practice data unchanged.

\- Maintain backup metadata in JSON manifests.

\- Use local synthetic data only.

\- Restore the original backup bytes after corruption testing.



\## 8. Assumptions



\- The practice dataset is fictional.

\- The Task 3 cost worksheet is the recovery baseline.

\- SHA-256 is used for file-integrity verification.

\- The latest available manifest identifies the backup used.

\- Backup storage is local to this demonstration project.



\## 9. Limitations



\- This is a local recovery simulation, not a production disaster recovery system.

\- No cloud-provider backup services are configured.

\- No automatic scheduling or remote backup storage is implemented.

\- Recovery time and recovery point objectives are not defined.

\- The procedure does not protect against loss of the entire local machine.



\## 10. Conclusion



The project successfully demonstrates backup creation, checksum verification, rollback, recovery, and simulated failure validation.



All three validation tests passed. The recovery procedure is documented and reproducible.



