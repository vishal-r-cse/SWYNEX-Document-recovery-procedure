\# SWYNEX Internship – Task 4



\## Document Recovery Procedure



\### Project Overview



This project demonstrates backup, rollback, and recovery procedures using a fictional practice dataset from the SWYNEX Cloud Computing Internship.



Python scripts create timestamped backups, verify file integrity using SHA-256 checksums, restore previous versions, and recover missing files.



\### Features



\- Timestamped CSV backups

\- SHA-256 checksum verification

\- JSON backup manifests

\- Baseline rollback

\- Missing-file recovery

\- Corrupted-backup detection

\- Automated recovery validation

\- Recovery runbook documentation



\### Technology Stack



\- Python

\- Python standard library

\- CSV and JSON

\- SHA-256



\### Project Structure



```text

data/

&nbsp; original/

&nbsp; baseline/

&nbsp; backup/

&nbsp; recovered/

src/

&nbsp; backup.py

&nbsp; rollback.py

&nbsp; recovery.py

&nbsp; validate\_recovery.py

docs/

&nbsp; recovery-runbook.md

&nbsp; decisions.md

validation/

&nbsp; validation-template.csv

&nbsp; validation-results.csv

evidence/

&nbsp; screenshots/

README.md

requirements.txt

.gitignore

```



\### How to Run



Run these commands from the project directory.



Create backup:



```powershell

python src/backup.py

```



Perform rollback:



```powershell

python src/rollback.py

```



Perform recovery:



```powershell

python src/recovery.py

```



Run validation:



```powershell

python src/validate\_recovery.py

```



\### Validation Results



| Test | Result |

|---|---|

| T01 Normal backup and recovery | PASS |

| T02 Missing baseline file | PASS |

| T03 Corrupted backup detection | PASS |



\*\*Total tests:\*\* 3  

\*\*Passed:\*\* 3  

\*\*Failed:\*\* 0



\### Documentation



\- `docs/recovery-runbook.md`

\- `docs/decisions.md`



\### Limitations



This is a local simulation using fictional practice data. It does not connect to a real cloud provider, production system, or remote backup service.



\### Internship



SWYNEX Technologies – Cloud Computing Internship



\*\*Task 4:\*\* Document Recovery Procedure

