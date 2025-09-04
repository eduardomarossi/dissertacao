#!/bin/bash
#XLS_HOME=/home/eduardo/bin/xls-git
if [ -z "$1" ]
  then
    echo "No argument supplied"
    exit
fi
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: xls_codegen $1" >> progress.local
cd $1
$XLS_HOME/bazel-bin/xls/tools/opt_main main.ir --stderrthreshold 0 --v 1 --use_context_narrowing_analysis=true --enable_resource_sharing=true > main.ir_optimized
cd ..
