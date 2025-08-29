from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

class ReceptiveFieldCalculator:
    """Simple calculator for neural network receptive fields"""
    
    def __init__(self):
        self.layers = []
        self.current_rf = 1  # Start with 1x1 receptive field
        self.current_stride = 1
        self.current_padding = 0
    
    def add_conv_layer(self, kernel_size, stride=1, padding=0):
        """Add a convolutional layer and update receptive field"""
        layer_info = {
            'type': 'Conv2D',
            'kernel_size': kernel_size,
            'stride': stride,
            'padding': padding
        }
        
        # Calculate new receptive field
        # RF_new = RF_old + (kernel_size - 1) * stride_old
        self.current_rf = self.current_rf + (kernel_size - 1) * self.current_stride
        self.current_stride *= stride
        
        layer_info['rf_after'] = self.current_rf
        layer_info['stride_after'] = self.current_stride
        
        self.layers.append(layer_info)
        return layer_info
    
    def add_maxpool_layer(self, pool_size, stride=None):
        """Add a max pooling layer and update receptive field"""
        if stride is None:
            stride = pool_size  # Default stride equals pool size
            
        layer_info = {
            'type': 'MaxPool2D',
            'pool_size': pool_size,
            'stride': stride
        }
        
        # Calculate new receptive field
        self.current_rf = self.current_rf + (pool_size - 1) * self.current_stride
        self.current_stride *= stride
        
        layer_info['rf_after'] = self.current_rf
        layer_info['stride_after'] = self.current_stride
        
        self.layers.append(layer_info)
        return layer_info
    
    def reset(self):
        """Reset the calculator"""
        self.layers = []
        self.current_rf = 1
        self.current_stride = 1
        self.current_padding = 0

# Global calculator instance
calculator = ReceptiveFieldCalculator()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/add_layer', methods=['POST'])
def add_layer():
    """Add a layer via AJAX"""
    data = request.get_json()
    layer_type = data.get('type')
    
    try:
        if layer_type == 'conv':
            kernel_size = int(data.get('kernel_size', 3))
            stride = int(data.get('stride', 1))
            padding = int(data.get('padding', 0))
            layer_info = calculator.add_conv_layer(kernel_size, stride, padding)
            
        elif layer_type == 'maxpool':
            pool_size = int(data.get('pool_size', 2))
            stride = int(data.get('stride', pool_size))
            layer_info = calculator.add_maxpool_layer(pool_size, stride)
            
        else:
            return jsonify({'error': 'Invalid layer type'}), 400
            
        return jsonify({
            'success': True,
            'layer': layer_info,
            'all_layers': calculator.layers,
            'current_rf': calculator.current_rf
        })
        
    except ValueError as e:
        return jsonify({'error': 'Invalid input values'}), 400

@app.route('/reset', methods=['POST'])
def reset():
    """Reset the calculator"""
    calculator.reset()
    return jsonify({
        'success': True,
        'all_layers': [],
        'current_rf': 1
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)