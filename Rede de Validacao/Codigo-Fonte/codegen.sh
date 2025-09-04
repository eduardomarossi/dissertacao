#!/bin/bash
filename=$(pwd)/main.cc
extension="${filename##*.}"
basename="${filename%.*}"
CODEGEN_ARGS="--delay_model=unit --pipeline_stages=1"
export CPLUS_INCLUDE_PATH="${CPLUS_INCLUDE_PATH:+${CPLUS_INCLUDE_PATH}:}$(pwd)/include"
codegen_main $CODEGEN_ARGS $basename.ir_optimized > $basename.v
retVal=$?
if [ $retVal -ne 0 ]; then
    echo "codegen_main: Error generating $basename.v"
    exit $retVal
fi
echo "SUCCESS"
exit 0