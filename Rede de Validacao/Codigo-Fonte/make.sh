#!/bin/bash
filename=$(pwd)/main.cc
extension="${filename##*.}"
basename="${filename%.*}"
rm $basename.ir
rm $basename.ir_optimized
rm $basename.v

export CPLUS_INCLUDE_PATH="${CPLUS_INCLUDE_PATH:+${CPLUS_INCLUDE_PATH}:}$(pwd)/include"

xlscc --print_optimization_warnings=1 --alsologtostderr=1 --logtostderr=1 --stderrthreshold=0 --v=1 main.cc  --defines __SYNTHESIS__  > main.ir

retVal=$?
if [ $retVal -ne 0 ]; then
    echo "xlscc: Error processing $basename.cc"
    exit $retVal
fi