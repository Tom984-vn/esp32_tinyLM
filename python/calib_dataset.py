from datasets import load_dataset
from transformers import AutoTokenizer
import numpy as np

tokenizer = AutoTokenizer.from_pretrained("EleutherAI/gpt-neo-125M")
tokenizer.pad_token = tokenizer.eos_token

dataset = load_dataset("roneneldan/TinyStories", split="train[:500]")

stories = [item['text'] for item in dataset]

encoded_data = tokenizer(stories, padding='max_length', truncation=True, max_length=256, return_tensors="np")
calibration_tensors = encoded_data['input_ids']
np.save("calibration_data.npy", calibration_tensors)



