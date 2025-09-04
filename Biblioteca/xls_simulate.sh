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
$XLS_HOME/bazel-bin/xls/tools/eval_ir_main --input_file=sim_xls_input.txt --stderrthreshold 0 --v 1 main.ir_optimized > sim_xls_results.txt
cd ..
