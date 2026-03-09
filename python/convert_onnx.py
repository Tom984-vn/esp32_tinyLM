import torch
from transformers import AutoModelForCausalLM

def convert_onnx():
    model_id = "roneneldan/TinyStories-1M"
    model = AutoModelForCausalLM.from_pretrained(
        model_id, 
        torch_dtype=torch.float32,
        use_cache=False,           
        attn_implementation="eager" # 
    )

    dummy_input = torch.randint(0, 50257, (1, 10))

    torch.onnx.export(
        model,
        dummy_input,
        "tinystories1m.onnx",
        export_params=True,
        opset_version=15,          # Thử nâng lên 15, ESP-DL vẫn hiểu tốt
        do_constant_folding=True,
        input_names=['input_ids'],
        output_names=['output'],
        # XÓA bỏ dynamic_axes nếu không thực sự cần thiết 
        # Hoặc nếu dùng, hãy đảm bảo không cài dynamo=True
    )
    print("Xong! Bạn đã có file tinystories1m.onnx")

if __name__ == "__main__":
    convert_onnx()