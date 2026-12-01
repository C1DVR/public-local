# Scheduled Backups – Technical Documentation
## 1. Objective
Implement a scheduled backup mechanism for tables stored in IBM Cloud Object Storage (COS), replacing the existing Hadoop backup process.
The solution supports:
- Snapshot backups of `conformed` tables.
- Snapshot backups of `reporting` tables.
- Retention policies for backup snapshots.
- Table configuration through a CSV file.
- Backup execution without Spark.
- Server-side COS-to-COS copies.
- Safe testing through `dry_run`.
- Integration of `defaultbox` backup into its own ETL workflow.
---
## 2. Scope
### Included
The solution supports the following logical layers:
| Logical layer | Source layer | Backup layer |
|---|---|---|
| `conformed` | `conformed_layer` | `bkp_conformed_layer` |
| `reporting` | `reporting_layer` | `bkp_reporting_layer` |
| `defaultbox` | `defaultbox_layer` | `bkp_defbox_layer` |
### Not included
`riskdb` is **not part of the backup solution scope**.
The agreed scope is exclusively:
```text
conformed
reporting
defaultbox
```
---
## 3. Functional Requirements
The solution has been implemented according to the following requirements.
### Backup
- Backups are executed using Python and Airflow.
- Spark is not used.
- Copies are performed directly from COS to COS.
- Objects are not downloaded locally.
- Source table objects are preserved.
- Each backup snapshot is associated with its reference/business date.
The date format used is:
```text
YYYYMMDD
```
Example:
```text
20261201
```
Backup snapshots are stored using:
```text
dat_comp_bkp=YYYYMMDD
```
Example:
```text
bkp_reporting_layer/
└── t_ctr_codpra_decifr/
    └── dat_comp_bkp=20261201/
        ├── part-00000-...
        ├── part-00011-...
        └── _SUCCESS
```
---
## 4. CSV Configuration
Backup configuration is controlled by a CSV file stored in the TECH bucket.
Configured logical path:
```text
AP91055/airflow/tech_layer/backup_config.csv
```
The application obtains the location through:
```python
BACKUP_CONFIG_PATH
```
### Format
```csv
table_name,layer,periodicity,is_disabled,retention
t_sup_codndg_decifr,conformed,1234567,false,2
t_ctr_codpra_decifr,reporting,1234567,false,2
```
### Fields
#### `table_name`
Name of the table to back up.
Example:
```text
t_ctr_codpra_decifr
```
#### `layer`
Supported values:
```text
conformed
reporting
defaultbox
```
#### `periodicity`
Represents ISO weekday numbers:
```text
1 = Monday
2 = Tuesday
3 = Wednesday
4 = Thursday
5 = Friday
6 = Saturday
7 = Sunday
```
Example:
```text
12345
```
means Monday to Friday.
```text
1234567
```
means every day.
#### `is_disabled`
Allows new backups for a table to be temporarily disabled.
Supported values:
```text
true
false
```
#### `retention`
Defines the backup retention period.
The current implementation interprets this value in **months**.
Example:
```text
2
```
means that backups are retained for two months.
---
## 5. Implemented Components
The solution is split into several modules to separate configuration, COS operations, retention and Airflow orchestration.
```text
airflow/
└── dags/
    ├── backup/
    │   └── DAG_backup.py
    │
    ├── taskgroups/
    │   └── tg_backup.py
    │
    └── shared/
        ├── config/
        │   └── config.py
        │
        └── utils/
            ├── backup_config_utils.py
            ├── backup_cos_utils.py
            ├── backup_retention_utils.py
            └── backup_service.py
```
---
## 6. `backup_config_utils.py`
This module is responsible for:
- Reading the CSV configuration from COS.
- Validating the CSV structure.
- Converting rows into configuration objects.
- Validating supported layers.
- Validating periodicity.
- Validating `is_disabled`.
- Validating retention.
- Detecting duplicate configurations.
- Determining whether a backup is due for a given reference date.
Configuration object:
```python
@dataclass(frozen=True)
class BackupConfig:
    table_name: str
    layer: str
    periodicity: str
    is_disabled: bool
    retention: int
```
Implemented validations include:
```text
Empty CSV
Invalid columns
Malformed rows
Empty table_name
Unsupported layer
Invalid periodicity
Invalid is_disabled value
Non-numeric retention
retention <= 0
Duplicate layer/table configuration
```
The weekday selection logic uses:
```python
reference_date.isoweekday()
```
Therefore:
```text
Monday = 1
Sunday = 7
```
---
## 7. `backup_cos_utils.py`
This module contains low-level COS operations.
Main functions:
```text
split_cos_path()
list_backup_objects()
copy_backup_objects()
build_backup_paths()
cleanup_incomplete_backup()
```
### Path Generation
`build_backup_paths()` dynamically resolves the source and backup location depending on the logical layer.
```text
conformed
    conformed_layer
        ↓
    bkp_conformed_layer
reporting
    reporting_layer
        ↓
    bkp_reporting_layer
defaultbox
    defaultbox_layer
        ↓
    bkp_defbox_layer
```
Target structure:
```text
<table>/
└── dat_comp_bkp=YYYYMMDD/
```
Example:
```text
data/bkp_reporting_layer/
└── t_ctr_codpra_decifr/
    └── dat_comp_bkp=20261201/
```
---
## 8. `backup_service.py`
This module contains the main backup business logic.
Main functions:
```text
backup_table()
retention_table()
```
---
## 9. Single Table Backup Flow
```mermaid
flowchart TD
    A[Backup table requested] --> B[Build source and target paths]
    B --> C[List source objects]
    C --> D{Objects found?}
    D -- No --> E[Fail execution]
    D -- Yes --> F{dry_run?}
    F -- Yes --> G[Return simulation result]
    F -- No --> H{Source has _SUCCESS?}
    H -- No --> I[Fail: incomplete source]
    H -- Yes --> J[Check destination]
    J --> K{Backup already completed?}
    K -- Yes --> L[Return already_exists]
    K -- No --> M{Incomplete previous backup?}
    M -- Yes --> N[Clean incomplete destination]
    M -- No --> O[Continue]
    N --> O
    O --> P[Create _BACKUP_IN_PROGRESS]
    P --> Q[Copy COS objects server-side]
    Q --> R[Validate copied object sizes]
    R --> S[Re-read source state]
    S --> T{Source changed?}
    T -- Yes --> U[Fail backup]
    T -- No --> V[Create target _SUCCESS]
    V --> W[Delete _BACKUP_IN_PROGRESS]
    W --> X[Backup SUCCESS]
```
---
## 10. Snapshot Consistency
The source table may potentially change while a backup is being created.
Several safeguards were implemented to reduce the risk of generating an inconsistent snapshot.
### Source `_SUCCESS`
Before starting a real backup, the source is checked for:
```text
_SUCCESS
```
If the marker does not exist, the backup fails with:
```text
Source snapshot is not complete
```
and no copy is started.
### Source State
Before starting the copy, the following properties are stored for every source object:
```text
Key
Size
ETag
LastModified
```
Conceptually:
```python
source_state = {
    obj["Key"]: (
        obj["Size"],
        obj.get("ETag"),
        obj.get("LastModified"),
    )
}
```
After all objects have been copied, the source is listed again.
If:
```text
source_state != current_state
```
the backup fails with:
```text
Source snapshot changed during backup
```
This prevents a backup from being marked as valid when the source table changes while the snapshot is being created.
---
## 11. Backup State Markers
Two control markers are used.
### `_BACKUP_IN_PROGRESS`
Created when a real backup starts:
```text
_BACKUP_IN_PROGRESS
```
It identifies a snapshot that has started but has not yet been successfully completed.
### `_SUCCESS`
The target `_SUCCESS` marker is created only after:
1. All required objects have been copied.
2. Object sizes have been validated.
3. The source has been checked again for changes.
Therefore:
```text
_SUCCESS
```
represents a successfully completed backup snapshot.
---
## 12. Recovery from Incomplete Backups
If a backup execution finds objects under the target snapshot but no `_SUCCESS` marker, the backup is considered incomplete.
```text
destination exists
        +
no _SUCCESS
        ↓
incomplete backup detected
        ↓
cleanup destination
        ↓
new backup
```
This allows subsequent runs to recover automatically from interrupted or partially completed copies.
---
## 13. Idempotency
If the target backup partition already contains:
```text
_SUCCESS
```
the backup is not copied again.
The service returns:
```text
status = already_exists
copied_objects = 0
copied_bytes = 0
```
This allows the same DAG/date combination to be executed again without duplicating an already completed backup.
This behavior has been validated during DEV testing.
---
## 14. Dry Run
The solution supports safe execution simulation without modifying COS.
### Backup
```json
{
  "dry_run": true
}
```
In this mode the system:
- Resolves source and destination paths.
- Reads the configuration CSV.
- Selects eligible tables.
- Lists source objects.
- Calculates the number of objects.
- Calculates the total number of bytes.
- Produces execution logs.
No objects are copied.
### Retention
Retention has an independent simulation flag:
```json
{
  "retention_dry_run": true
}
```
This allows expired backup partitions to be identified without deleting them.
### Additional Safety Validation
The following combination is rejected:
```text
backup dry-run
+
real retention
```
In other words:
```python
dry_run == True
retention_dry_run == False
```
raises an error.
---
## 15. Retention
The retention policy is executed after the backup phase.
```mermaid
flowchart TD
    A[Read retention from CSV] --> B[Calculate retention cutoff]
    B --> C[List dat_comp_bkp partitions]
    C --> D[Compare partition dates]
    D --> E{Partition expired?}
    E -- No --> F[Keep partition]
    E -- Yes --> G{retention dry_run?}
    G -- Yes --> H[Log expired partition]
    G -- No --> I[Delete all partition objects]
```
Only partitions matching the expected format are considered:
```text
dat_comp_bkp=YYYYMMDD
```
---
## 16. Real Retention Validation
A retention test was performed using an historical partition under:
```text
bkp_reporting_layer/t_ctr_codpra_decifr/
```
with:
```text
retention = 2 months
```
During the first execution:
```text
retention_dry_run = true
```
the system correctly detected:
```text
expired_partitions = 1
deleted_objects = 0
```
The test was then repeated using:
```text
retention_dry_run = false
```
and the expired backup partition was successfully removed.
---
## 17. `tg_backup.py`
A reusable Airflow TaskGroup was implemented to avoid duplicating backup logic.
Main factory function:
```python
create_backup_taskgroup(
    layer,
    group_id,
    dat_comp=None,
)
```
Each TaskGroup contains:
```text
load_config
      ↓
execute_backups
      ↓
apply_retention
```
```mermaid
flowchart LR
    A[load_config] --> B[execute_backups]
    B --> C[apply_retention]
```
---
## 18. Main Backup DAG
The current architecture uses a single Airflow DAG:
```text
backup
```
The DAG contains two independent TaskGroups:
```text
tg_backup_conformed
tg_backup_reporting
```
```mermaid
flowchart TB
    DAG[backup DAG]
    DAG --> C[tg_backup_conformed]
    DAG --> R[tg_backup_reporting]
    C --> C1[load_config]
    C1 --> C2[execute_backups]
    C2 --> C3[apply_retention]
    R --> R1[load_config]
    R1 --> R2[execute_backups]
    R2 --> R3[apply_retention]
```
The CSV determines which tables are configured for each layer.
If no tables are configured for a layer:
```text
tables = 0
```
and the corresponding TaskGroup completes successfully.
---
## 19. `dat_comp`
The backup snapshot date represents the reference/business date of the processing flow.
Required format:
```text
YYYYMMDD
```
Example:
```text
20261201
```
A two-digit-year representation such as:
```text
261201
```
must not be used.
The reusable TaskGroup accepts:
```python
dat_comp: str = None
```
and parses it using:
```python
datetime.strptime(
    str(dat_comp),
    "%Y%m%d"
).date()
```
The implemented date resolution supports:
```text
dat_comp
   ↓
reference_date
   ↓
logical_date
```
When `dat_comp` is explicitly supplied by the calling flow, that value takes precedence.
---
## 20. Verified Physical COS Results
The real backup operation was verified using WinSCP.
Example reporting result:
```text
bkp_reporting_layer/
└── t_ctr_codpra_decifr/
    └── dat_comp_bkp=20261201/
        ├── _SUCCESS
        ├── part-00000-...
        └── part-00011-...
```
A real backup for the `conformed` layer was also successfully validated.
---
## 21. Tests Performed
| Test | Status |
|---|---|
| CSV configuration loading | PASS |
| CSV validation | PASS |
| Layer filtering | PASS |
| Empty layer handling | PASS |
| Conformed dry-run | PASS |
| Reporting dry-run | PASS |
| Conformed real backup | PASS |
| Reporting real backup | PASS |
| Existing backup / idempotency | PASS |
| Retention dry-run | PASS |
| Real retention deletion | PASS |
| `dat_comp` using `YYYYMMDD` | PASS |
### Conformed Real Backup
Real COS-to-COS copy executed and physically verified.
### Reporting Real Backup
Tested table:
```text
t_ctr_codpra_decifr
```
Target:
```text
bkp_reporting_layer/
└── t_ctr_codpra_decifr/
    └── dat_comp_bkp=20261201/
```
Parquet objects and `_SUCCESS` were successfully created.
### Idempotency
A repeated execution for an already completed snapshot returns:
```text
Backup already completed
```
without copying the data again.
### Real Retention
Retention was executed using:
```text
retention_dry_run = false
```
and the expired backup partition was physically removed.
---
## 22. Pending Tests
### 22.1 Trigger from ETL Flow
**Status: PENDING**
The `backup` DAG has currently been validated through manual executions.
An end-to-end execution still needs to be validated:
```text
ETL finishes successfully
        ↓
trigger backup
        ↓
backup DAG
        ↓
tg_backup_conformed
+
tg_backup_reporting
```
A key part of this test is validating automatic propagation of:
```text
dat_comp
```
without manually supplying the value in Airflow.
---
### 22.2 DefaultBox Integration
**Status: PENDING**
DefaultBox is not intended to become a third independent flow inside the standalone `backup` DAG.
The backup TaskGroup must be integrated directly into the existing DefaultBox DAG.
Confirmed integration point:
```text
after t_def_pivot_clcp
```
Target architecture:
```mermaid
flowchart LR
    A[t_def_pivot_clcp] --> B[tg_backup_defaultbox]
    B --> C[Next DefaultBox task]
    C --> D[Remaining DefaultBox flow]
```
The integration should reuse:
```python
create_backup_taskgroup(
    layer="defaultbox",
    group_id="tg_backup_defaultbox",
    dat_comp=...
)
```
---
### 22.3 DefaultBox Real Backup
**Status: PENDING**
The following flow still needs to be validated:
```text
defaultbox_layer
        ↓
bkp_defbox_layer
```
The test must validate:
- CSV configuration.
- Periodicity.
- `dat_comp`.
- Real COS copy.
- `_SUCCESS`.
- Retention.
---
### 22.4 Source Modification During Backup
**Status: IMPLEMENTED / TEST PENDING**
Protection is implemented through:
```text
source_state
vs
current_state
```
Expected failure:
```text
Source snapshot changed during backup
```
---
### 22.5 Interrupted Backup Recovery
**Status: IMPLEMENTED / TEST PENDING**
Implemented flow:
```text
detect incomplete backup
        ↓
cleanup incomplete backup
        ↓
retry copy
```
A controlled test is still required using:
```text
_BACKUP_IN_PROGRESS
```
without:
```text
_SUCCESS
```
---
### 22.6 Disabled Table
**Status: TEST PENDING**
The following configuration must be explicitly tested:
```text
is_disabled=true
```
Expected behavior:
```text
No new backup snapshot is generated
```
---
### 22.7 Periodicity
**Status: TEST PENDING**
Example:
```text
periodicity=6
```
should only be eligible on Saturday.
Example:
```text
periodicity=12345
```
should only be eligible from Monday to Friday.
---
## 23. Current Project Status
```text
CSV configuration                  ✅
CSV validation                     ✅
Conformed routing                  ✅
Reporting routing                  ✅
DefaultBox routing utilities       ✅
COS path generation                ✅
dat_comp YYYYMMDD                  ✅
Dry-run backup                     ✅
Real COS copy                      ✅
Source _SUCCESS validation         ✅
Backup completion marker           ✅
Idempotency                        ✅
Incomplete backup cleanup logic    ✅
Source consistency protection      ✅
Retention calculation              ✅
Retention dry-run                  ✅
Real retention deletion            ✅
Unified backup DAG                 ✅
Conformed real test                ✅
Reporting real test                ✅
ETL → backup integration           ⏳
DefaultBox DAG integration         ⏳
DefaultBox real backup test        ⏳
Source-change failure test         ⏳
Interrupted-backup recovery test   ⏳
Periodicity edge tests             ⏳
Disabled-table test                ⏳
```
---
## 24. End-to-End Target Architecture
```mermaid
flowchart TB
    CSV[backup_config.csv<br/>TECH bucket]
    ETL[Conformed / Reporting ETL]
    B[backup DAG]
    C[tg_backup_conformed]
    R[tg_backup_reporting]
    BC[bkp_conformed_layer]
    BR[bkp_reporting_layer]
    ETL --> B
    CSV --> C
    CSV --> R
    B --> C
    B --> R
    C --> BC
    R --> BR
    DB[DefaultBox DAG]
    CLCP[t_def_pivot_clcp]
    TGD[tg_backup_defaultbox]
    BD[bkp_defbox_layer]
    NEXT[Next DefaultBox tasks]
    DB --> CLCP
    CLCP --> TGD
    CSV --> TGD
    TGD --> BD
    TGD --> NEXT
```
---
## 25. Safety Mechanisms
| Protection | Implemented |
|---|---|
| Dry-run by default | Yes |
| Separate retention dry-run | Yes |
| Prevent real retention during backup simulation | Yes |
| Validate source objects exist | Yes |
| Require source `_SUCCESS` | Yes |
| Detect existing completed backup | Yes |
| Detect incomplete backup | Yes |
| Clean incomplete destination before retry | Yes |
| Temporary `_BACKUP_IN_PROGRESS` marker | Yes |
| Verify object size after copy | Yes |
| Detect source modification during copy | Yes |
| Create target `_SUCCESS` only after validation | Yes |
| Validate retention > 0 | Yes |
| Validate configured layer | Yes |
| Validate table name | Yes |
| Prevent duplicate CSV configurations | Yes |
---
## 26. Execution Examples
### Full Simulation
```json
{
  "dat_comp": "20261201",
  "dry_run": true,
  "retention_dry_run": true
}
```
Result:
```text
backup: SIMULATION
retention: SIMULATION
```
No COS objects are modified.
### Real Backup with Simulated Retention
```json
{
  "dat_comp": "20261201",
  "dry_run": false,
  "retention_dry_run": true
}
```
Result:
```text
backup: REAL
retention: SIMULATION
```
### Full Real Execution
```json
{
  "dat_comp": "20261201",
  "dry_run": false,
  "retention_dry_run": false
}
```
Result:
```text
backup: REAL
retention: REAL
```
---
## 27. Recommended Validation Sequence
```text
1. CSV validation
        ↓
2. Backup dry-run
        ↓
3. Real backup + retention dry-run
        ↓
4. Physical COS validation
        ↓
5. Real retention test
        ↓
6. ETL-triggered backup execution
        ↓
7. DefaultBox integration
        ↓
8. Failure and recovery tests
        ↓
9. QUAL validation
        ↓
10. PREPROD / PROD deployment
```
---
## 28. Current Conclusion
The core Scheduled Backups mechanism is operational.
DEV testing has demonstrated the following end-to-end technical flow:
```text
backup_config.csv
        ↓
Airflow
        ↓
Layer/table selection
        ↓
COS source discovery
        ↓
Server-side COS copy
        ↓
dat_comp_bkp=YYYYMMDD snapshot
        ↓
_SUCCESS
        ↓
Retention
```
The following behaviors have been physically validated in COS:
- Snapshot creation.
- Object copy.
- Backup partition structure.
- `dat_comp_bkp=YYYYMMDD`.
- `_SUCCESS` creation.
- Idempotent re-execution.
- Expired partition detection.
- Real deletion through retention.
The main remaining work is focused on:
```text
ETL integration
DefaultBox integration
Failure/recovery testing
Periodicity testing
Disabled-table testing
Higher-environment validation
```
The current implementation provides a reusable backup framework supporting:
```text
conformed
reporting
defaultbox
```
while keeping configuration centralized in the TECH COS CSV and separating COS operations, retention logic and Airflow orchestration into reusable components.