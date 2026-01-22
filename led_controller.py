try:
    from rgbmatrix import RGBMatrix, RGBMatrixOptions  # type: ignore
except ImportError:
    # This will only work on Raspberry Pi with rpi-rgb-led-matrix installed
    pass

class LEDController:
    def __init__(self, width=64, height=64):
        self.width = width
        self.height = height
        
        # Configure the matrix
        options = RGBMatrixOptions()
        options.rows = height
        options.cols = width
        options.chain_length = 1
        options.parallel = 1
        options.hardware_mapping = 'regular'
        options.gpio_slowdown = 2  # May need adjustment
        
        self.matrix = RGBMatrix(options=options)
        self.canvas = self.matrix.CreateFrameCanvas()
    
    def display_frame(self, pixels):
        """Display a frame on the LED matrix"""
        for y in range(self.height):
            for x in range(self.width):
                idx = y * self.width + x
                if idx < len(pixels):
                    r, g, b = pixels[idx]
                    self.canvas.SetPixel(x, y, r, g, b)
        
        self.canvas = self.matrix.SwapOnVSync(self.canvas)
    
    def clear(self):
        self.canvas.Clear()
        self.matrix.SwapOnVSync(self.canvas)