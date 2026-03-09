import os
import numpy as np
from esp_ppq import QuantizationSettingFactory
from esp_ppq.api import espdl_quantize_onnx, get_target_platform
import torch
from torch.utils.data import DataLoader
from torch.utils.data import Dataset
import onnx
from onnxsim import simplify

calib_data = np.load("python/calibration_data.npy")

def quant_tinystories():
    BATCH_SIZE = 50
    INPUT_SHAPE = calib_data.shape
    DEVICE = "cpu"
    TARGET = "esp32s3"
    NUMBER_OF_BITS = 8
    script_dir = os.path.dirname(os.path.abspath(__file__))
    print(script_dir)
    ONNX_PATH = os.path.join(
        script_dir, "tinystories1m.onnx"
    )
    ESPDL_MODLE_PATH = os.path.join(
        script_dir,
        "tinystories1m_8b.espdl",
    )

    model = onnx.load(ONNX_PATH)

    #Tf is the code below doing?
    sim = True
    if sim:
        model, check = simplify(model)
        assert check, "Simplified ONNX model could not be validated"
    onnx.save(onnx.shape_inference.infer_shapes(model), ONNX_PATH)

    dataset = DataLoader(dataset = calib_data, batch_size = BATCH_SIZE, shuffle=False)

    def collate_fn(batch: torch.Tensor) -> torch.Tensor:
        return batch.to(DEVICE)
    
    quant_setting = QuantizationSettingFactory.espdl_setting()

    quant_ppq_graph = espdl_quantize_onnx(
        onnx_import_file=ONNX_PATH,
        espdl_export_file=ESPDL_MODLE_PATH,
        calib_dataloader=dataset,
        calib_steps= 32,
        input_shape= INPUT_SHAPE,
        target=TARGET,
        num_of_bits=NUMBER_OF_BITS,
        collate_fn=collate_fn,
        setting=quant_setting,
        device=DEVICE,
        error_report=True,
        skip_export=False,
        export_test_values=False,
        verbose=0,
        inputs=None,
    )
    return quant_ppq_graph

if __name__ == "__main__":
    quant_tinystories()