# Neural Network Receptive Field Calculator

A simple Flask web application that helps you calculate the receptive field of neural networks as you add layers.

## What is a Receptive Field?

The receptive field is the area of the input image that affects a particular output pixel. As you add more layers to your neural network, the receptive field grows, allowing the network to "see" larger portions of the input.

## Features

- Add Conv2D layers with customizable kernel size, stride, and padding
- Add MaxPool2D layers with customizable pool size and stride
- Real-time receptive field calculation
- Visual layer history
- Simple, beginner-friendly interface

## How to Run

1. **Install dependencies** (using uv):
   ```bash
   uv sync
   ```

2. **Run the Flask application**:
   ```bash
   python receptive_field_app.py
   ```

3. **Open your browser** and go to:
   ```
   http://localhost:5000
   ```

## How to Use

1. **Add a Conv2D layer**:
   - Select "Convolutional Layer" from the dropdown
   - Set kernel size (e.g., 3 for 3×3 kernel)
   - Set stride (default: 1)
   - Set padding (default: 0)
   - Click "Add Layer"

2. **Add a MaxPool2D layer**:
   - Select "Max Pooling Layer" from the dropdown
   - Set pool size (e.g., 2 for 2×2 pooling)
   - Set stride (default: same as pool size)
   - Click "Add Layer"

3. **View results**:
   - The current receptive field is displayed at the top
   - Layer history shows all added layers
   - Each layer shows the receptive field after that layer

## Example

Try this sequence:
1. Add Conv2D (kernel=3, stride=1) → RF: 3×3
2. Add MaxPool2D (pool=2, stride=2) → RF: 4×4
3. Add Conv2D (kernel=3, stride=1) → RF: 6×6

## Understanding the Math

- **Conv2D**: RF_new = RF_old + (kernel_size - 1) × stride_old
- **MaxPool2D**: RF_new = RF_old + (pool_size - 1) × stride_old

The stride accumulates as you add more layers!