class Ball:
    def __init__(self):
        self.x = 200
        self.y = 200
        self.radius = 25
        self.speed = 20

    def move(self, keys, width, height):
        if keys[0] and self.x - self.radius > 0:
            self.x -= self.speed
        if keys[1] and self.x + self.radius < width:
            self.x += self.speed
        if keys[2] and self.y - self.radius > 0:
            self.y -= self.speed
        if keys[3] and self.y + self.radius < height:
            self.y += self.speed