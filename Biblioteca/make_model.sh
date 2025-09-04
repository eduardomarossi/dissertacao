#!/bin/bash
MYPWD=$(pwd)
echo $MYPWD
if [ -z "$1" ]
  then
    echo "No argument supplied"
    exit
fi
cd $MYPWD
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: clean.py $1" >> progress.local
python3 clean.py $1
cd $MYPWD
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: reference.py $1" >> progress.local
python3 reference.py $1
cd $MYPWD
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: generate_c.py $1" >> progress.local
python3 generate_c.py $1
cd $MYPWD
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: xls_test_generator $1" >> progress.local
python3 xls_test_generator.py $1
cd $MYPWD
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: quartus_generator $1" >> progress.local
python3 quartus_generator.py $1
cd $MYPWD
./xls_make.sh $1
cd $MYPWD
./xls_optimize.sh $1
#cd $MYPWD
#./xls_simulate.sh $1
cd $MYPWD
./xls_codegen_fast.sh $1 unit 1
cd $MYPWD
cd $1
cp mlp_predict.v quartus1/
cd quartus1
chmod +x simulate.sh
chmod +x compile.sh
CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
echo "$CURRENT_TIME: quartus_simulate $1" >> $PWD/progress.local
./simulate.sh
#CURRENT_TIME=$(date +%Y%m%d_%H%M%S)
#echo "$CURRENT_TIME: quartus_compile $1" >> $PWD/progress.local
#./compile.sh
cp test_bench_results.csv ../
cd ..
cd ..
