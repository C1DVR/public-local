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