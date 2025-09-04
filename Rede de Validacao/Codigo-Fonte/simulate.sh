#!/bin/bash
JIT_ENABLED=true
filename=$(pwd)/main.c
extension="${filename##*.}"
basename="${filename%.*}"
#./make.sh
retVal=$?
if [ $retVal -ne 0 ]; then
    echo "make.sh: Error make"
    exit $retVal
fi
eval_ir_main --input_file=sim_categorical.txt  $basename.ir_optimized > sim_results.txt
if [ $retVal -ne 0 ]; then
    echo "eval_ir_main: TEST FAIL"
    exit $retVal
else
    echo "SUCCESS"
    exit 0
fi