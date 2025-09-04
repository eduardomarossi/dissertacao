#!/bin/bash
#XLS_HOME=/home/eduardo/bin/xls-git
if [ -z "$1" ]
  then
    echo "No argument supplied"
    exit
fi
if [ -z "$2" ]
  then
    echo "No argument supplied"
    exit
fi
if [ -z "$3" ]
  then
    echo "No argument supplied"
    exit
fi
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: xls_codegen $1" >> progress.local
cd $1
CODEGEN_ARGS="--delay_model=$2 --pipeline_stages=$3 --generator=pipeline --flop_inputs=false --flop_outputs=false --gate_recvs=false --array_index_bounds_checking=false --recover_after_minimizing_clock=true --minimize_clock_on_failure=true --clock_period_ps=1 --stderrthreshold 0 --v 1"
export CPLUS_INCLUDE_PATH="${CPLUS_INCLUDE_PATH:+${CPLUS_INCLUDE_PATH}:}$(pwd)/include"
$XLS_HOME/bazel-bin/xls/tools/codegen_main $CODEGEN_ARGS main.ir_optimized > mlp_predict.v
cd ..
