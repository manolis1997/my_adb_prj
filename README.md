# my_adb_prj

Databricks Asset Bundle με ένα serverless job (`my_adb_prj_job`) που εγκαθιστά το wheel του `my_adb_prj` και τρέχει το `notebook/first_notebook.ipynb`.

## Targets

| Target | Mode          | Workspace (CLI profile) | Root path                                                   |
|--------|---------------|-------------------------|-------------------------------------------------------------|
| `dev`  | `development` | `my-own-dev`            | `~/.bundle/my_adb_prj/dev` (default, ανά χρήστη)            |
| `prd`  | `production`  | `my-own-prd`            | `/Workspace/Shared/.bundle/my_adb_prj/prd`                  |

Κάθε target δείχνει στο host του αντίστοιχου workspace μέσω `workspace.host`. Περνάμε ρητά `--profile` ώστε να χρησιμοποιείται το σωστό credential.

## Deploy σε dev

```bash
databricks bundle validate -t dev --profile my-own-dev
databricks bundle deploy   -t dev --profile my-own-dev
databricks bundle run my_adb_prj_job -t dev --profile my-own-dev
```

Στο `dev` (development mode) τα resources παίρνουν prefix `[dev <user>]` και τα schedules είναι paused. Το ημερήσιο schedule του `my_adb_prj_job` (06:00 Europe/Athens) είναι `PAUSED` by default και γίνεται `UNPAUSED` μόνο στο `prd`, μέσω του variable `schedule_pause_status`.

## Deploy σε prd

```bash
databricks bundle validate -t prd --profile my-own-prd
databricks bundle deploy   -t prd --profile my-own-prd
databricks bundle run my_adb_prj_job -t prd --profile my-own-prd
```

> **Σημείωση:** Το `root_path` του `prd` είναι κάτω από `/Workspace/Shared`, που είναι εγγράψιμο από όλους τους χρήστες του workspace. Γι' αυτό το `bundle validate -t prd` βγάζει warning (και αποτυγχάνει με `--strict`). Αν θέλουμε περιορισμένη πρόσβαση, μεταφέρουμε το `root_path` σε φάκελο service principal ή ορίζουμε ρητά `permissions` στο bundle.
