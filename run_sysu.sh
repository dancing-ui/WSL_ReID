#!/bin/bash

LOG_FILE="debug-$(date +%Y-%m-%d-%H-%M-%S).log"

python monitor.py "python main.py \
    --dataset sysu \
    --debug wsl \
    --save-path sysu_agw \
    --arch resnet \
    --stage1-epoch 20 \
    --milestone 30 70 \
    --lr 0.0003 \
    --device 2 > \"$LOG_FILE\" 2>&1"

# nohup ./run_sysu.sh > "monitor-$(date +%Y-%m-%d-%H-%M-%S).log" 2>&1 &