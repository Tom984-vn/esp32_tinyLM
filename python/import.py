import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig

model_id = "roneneldan/TinyStories-1M"
model = AutoModelForCausalLM.from_pretrained(
    model_id, 
    torch_dtype=torch.float32,
    use_cache=False,           # QUAN TRỌNG: Tắt cache ở đây
    attn_implementation="eager" # Dùng bản thực thi chuẩn để dễ export
)

dummy_input = torch.randint(0, 50257, (1, 10))

torch.onnx.export(
    model,
    dummy_input, 
    "tinystories1m.onnx", 
    opset_version=14, # Opset 14 ổn định cho ESP-DL
    input_names=['input'], 
    output_names=['output'],
    dynamic_axes={'input': {1: 'sequence_length'}} # Cho phép độ dài câu thay đổi
)
print("Xong! Bạn đã có file tinystories1m.onnx")