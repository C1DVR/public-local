DYNAMIC_ALLOCATION=${DYNAMIC_ALLOCATION:-false}
DA_MIN_EXECUTORS=${DA_MIN_EXECUTORS:-1}
DA_INITIAL_EXECUTORS=${DA_INITIAL_EXECUTORS:-1}
DA_MAX_EXECUTORS=${DA_MAX_EXECUTORS:-2}
MEMORY_OVERHEAD_FACTOR=${MEMORY_OVERHEAD_FACTOR:-0.1}


DYNAMIC_ALLOCATION="{{ params.DynamicAllocation }}"
DA_MIN_EXECUTORS="{{ params.MinExecutors }}"
DA_INITIAL_EXECUTORS="{{ params.InitialExecutors }}"
DA_MAX_EXECUTORS="{{ params.MaxExecutors }}"
MEMORY_OVERHEAD_FACTOR="{{ params.MemoryOverheadFactor }}"

echo "Dynamic allocation: $DYNAMIC_ALLOCATION"
echo "Min executors: $DA_MIN_EXECUTORS"
echo "Initial executors: $DA_INITIAL_EXECUTORS"
echo "Max executors: $DA_MAX_EXECUTORS"
echo "Memory overhead factor: $MEMORY_OVERHEAD_FACTOR"

$SPARK_SUBMIT \
    --master $SPARK_MASTER_URL \
    --deploy-mode cluster \
    --name $SPARK_NAME \
    --driver-cores $DRIVER_CORES \
    --driver-memory $DRIVER_MEMORY \
    --num-executors $NUM_EXECUTORS \
    --executor-cores $EXECUTORS_CORE \
    --executor-memory $EXECUTORS_MEMORY \
    --class it.findomestic.QueryEngine.QueryEngine \
    ${SPARK_CONF_TENANT} \
    --conf "spark.dynamicAllocation.enabled=${DYNAMIC_ALLOCATION}" \
    --conf "spark.dynamicAllocation.minExecutors=${DA_MIN_EXECUTORS}" \
    --conf "spark.dynamicAllocation.initialExecutors=${DA_INITIAL_EXECUTORS}" \
    --conf "spark.dynamicAllocation.maxExecutors=${DA_MAX_EXECUTORS}" \
    --conf "spark.driver.memoryOverheadFactor=${MEMORY_OVERHEAD_FACTOR}" \
    --conf "spark.executor.memoryOverheadFactor=${MEMORY_OVERHEAD_FACTOR}" \
    --conf "spark.executor.extraJavaOptions=${SPARK_EXTRA_JAVA_OPTIONS}" \
    --conf "spark.driver.extraJavaOptions=${SPARK_EXTRA_JAVA_OPTIONS}" \
    $JAR_FILE \
    $TEMP_OUTPUT_PATH \
    "$QUERY"
