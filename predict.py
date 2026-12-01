import cv2
import numpy as np
import torch
import torch.nn as nn
from torchvision import models

KENGLIK, BALANDLIK = 160, 448
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def modelni_yukla(yol="model.pth"):
    model = models.resnet18(weights=None)
    model.fc = nn.Linear(model.fc.in_features, 1)
    model.load_state_dict(torch.load(yol, map_location=device))
    return model.to(device).eval()


def bashorat_qil(model, rasm_yoli):
    rasm = cv2.imread(rasm_yoli)
    rasm = cv2.cvtColor(rasm, cv2.COLOR_BGR2RGB)
    rasm = cv2.resize(rasm, (KENGLIK, BALANDLIK))
    rasm = rasm.astype(np.float32) / 255.0
    rasm = (rasm - np.array([0.485, 0.456, 0.406], dtype=np.float32)) / np.array([0.229, 0.224, 0.225], dtype=np.float32)
    rasm = torch.from_numpy(rasm.transpose(2, 0, 1)).unsqueeze(0).to(device)
    with torch.no_grad():
        return torch.sigmoid(model(rasm)).item()
