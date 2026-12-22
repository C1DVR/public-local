# Override the default GPG key path when provided by Airflow
if [[ "$SELECTED_SCRIPT" == "pre_ingestion" && -n "${VAULT_KEY_REF:-}" ]]; then
    export VAULT_CYPHER_PATH="$VAULT_KEY_REF"
fi