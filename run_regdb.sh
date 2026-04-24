#!/bin/bash
# TODO: 记得一定要改 --data-dir 啊！！！！
python monitor.py "python main.py --data-dir /home/reid/fengxu_workspace/vi-reid/datasets --dataset regdb --batch-size 12 --num_pos 12 --eps 0.3 --k-cmff 8 --k-cmff-test 8 --pretrained true > "debug-$(date +%Y-%m-%d-%H-%M-%S).log" 2>&1"

# nohup ./run_regdb.sh > "monitor-$(date +%Y-%m-%d-%H-%M-%S).log" 2>&1 &