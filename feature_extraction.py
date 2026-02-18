import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import numpy as np

def extract_features(image_path, output_path):
    # Load pretrained ResNet-50
    model = models.resnet50(pretrained=True)
    model.eval()

    # Remove final classification layer
    model = torch.nn.Sequential(*list(model.children())[:-1])

    # Image preprocessing
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
    ])

    image = Image.open(image_path).convert("RGB")
    image = transform(image).unsqueeze(0)

    # Extract features
    with torch.no_grad():
        features = model(image)

    features = features.numpy().flatten()

    # Save feature vector
    np.save(output_path, features)

    print("Feature extraction completed!")
