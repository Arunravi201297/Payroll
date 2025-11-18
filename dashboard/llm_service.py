from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

model_name = "HuggingFaceH4/zephyr-7b-alpha"

# Load tokenizer & model
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16,     # faster + less RAM
    device_map="auto"              # automatically uses CPU/GPU
)

def get_llm_response(prompt):
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=200,
        do_sample=True,
        temperature=0.7,
        top_p=0.9
    )
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
