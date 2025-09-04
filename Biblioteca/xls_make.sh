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
rm main.ir
rm main.ir_optimized
rm mlp_predict.v
export CPLUS_INCLUDE_PATH="${CPLUS_INCLUDE_PATH:+${CPLUS_INCLUDE_PATH}:}$(pwd)/../include"
$XLS_HOME/bazel-bin/xls/contrib/xlscc/xlscc --print_optimization_warnings=1 --alsologtostderr=1 --logtostderr=1 --stderrthreshold=0 --v=1 main.cc  --defines __SYNTHESIS__  > main.ir
cd ..
