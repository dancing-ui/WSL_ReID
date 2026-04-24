# 环境配置

```sh
uv venv --python 3.10
source .venv/bin/activate

# 先装普通包
uv pip install setproctitle==1.3.3 tqdm==4.65.0

# 再装 torch CUDA 11.8 对应版本
uv pip install torch==2.0.1+cu118 torchvision==0.15.2+cu118 torchaudio==2.0.2+cu118 \
  --index-url https://download.pytorch.org/whl/cu118
```