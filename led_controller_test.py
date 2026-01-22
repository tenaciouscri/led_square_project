import pygame

class LEDControllerTest:
    def __init__(self, width=64, height=64):
        self.width = width
        self.height = height
        pygame.init()
        self.screen = pygame.display.set_mode((width * 10, height * 10))
        pygame.display.set_caption("Mock LED Matrix")
        self.clock = pygame.time.Clock()

    def display_frame(self, pixels):
        # Handle pygame events to prevent freezing
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise KeyboardInterrupt("Window closed")
        
        # Debug: print pixel data info
        print(f"🎨 Displaying frame with {len(pixels)} pixels")
        if len(pixels) > 0:
            print(f"   First pixel: {pixels[0]}")
            print(f"   Expected: {self.width * self.height} pixels")
        
        for y in range(self.height):
            for x in range(self.width):
                idx = y * self.width + x
                if idx < len(pixels):
                    color = pixels[idx]
                    # Ensure color is a valid RGB tuple
                    if isinstance(color, (list, tuple)) and len(color) >= 3:
                        pygame.draw.rect(self.screen, color, (x * 10, y * 10, 10, 10))
                    else:
                        print(f"⚠️  Invalid color at {idx}: {color}")
                        pygame.draw.rect(self.screen, (255, 0, 255), (x * 10, y * 10, 10, 10))
        
        pygame.display.flip()
        self.clock.tick(60)  # Limit to 60 FPS

    def clear(self):
        # Handle pygame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise KeyboardInterrupt("Window closed")
        
        self.screen.fill((0, 0, 0))
        pygame.display.flip()