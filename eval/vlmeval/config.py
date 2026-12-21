from functools import partial

from .llm import LLaMA2, NousYi
from .vlm import LLaVA_Next
from .api import GPT4V  # harbor-parity: register the GPT wrapper

models = {
    'LLaMA2-7B': partial(LLaMA2, model_path='meta-llama/Llama-2-7b-hf'),
    'Nous_Yi_34B': partial(NousYi, model_path='NousResearch/Nous-Hermes-2-Yi-34B'),
    'llava_next_yi_34b': partial(LLaVA_Next, model_pth='llava-hf/llava-v1.6-34b-hf'),
}

# harbor-parity: upstream lists only local models, so the GPT wrapper in api/gpt.py
# cannot be selected from run.py. Wrapper defaults are kept (temperature 0,
# max_tokens 1024, img_size 512, img_detail low, retry 5, wait 5, timeout 60).
api_models = {
    'GPT4o_mini': partial(GPT4V, model='gpt-4o-mini-2024-07-18', verbose=False),
}

supported_VLM = {}
for model_set in [models, api_models]:
    supported_VLM.update(model_set)
