#!/bin/bash
opt_main main.ir --stderrthreshold 0 --v 1 --use_context_narrowing_analysis=true --enable_resource_sharing=true > main.ir_optimized
