class Object:
    pass

class Light(Object):
    def __init__(self, X, Y):
        self.X = X
        self.Y = Y

class Agent(Object):
    def __init__(self):
        self.program = None
        self.percept = None

    def sense(self, env):
        self.percept = env.getPercept(self)

    def do(self, command):
        pass

    def run(self, env):
        self.sense(env)
        command = self.program(self.percept)
        self.do(command)

class ThorAgent(Agent):
    def __init__(self, X, Y):
        super().__init__()
        self.X = X
        self.Y = Y

        def program(percept):
            light_x, light_y = percept
            direction = ""

            if self.Y > light_y:
                direction += "N"
            elif self.Y < light_y:
                direction += "S"

            if self.X > light_x:
                direction += "W"
            elif self.X < light_x:
                direction += "E"

            return direction if direction else "NoOp"

        self.program = program

    def do(self, command):
        print(command)

        if "N" in command:
            self.Y -= 1
        if "S" in command:
            self.Y += 1
        if "E" in command:
            self.X += 1
        if "W" in command:
            self.X -= 1

class Environment:
    def __init__(self, thor, light):
        self.thor = thor
        self.light = light

    def getPercept(self, agent):
        return (self.light.X, self.light.Y)

    def run(self, max_steps=50):
        print("\n=== Simulation started ===")
        for step in range(max_steps):
            print(f"Step {step}: Thor at ({self.thor.X},{self.thor.Y}), Light at ({self.light.X},{self.light.Y})")
            self.thor.run(self)

            if self.thor.X == self.light.X and self.thor.Y == self.light.Y:
                print("✅ Thor гэрэлд хүрлээ!")
                return

        print("⚠️ max_steps хүрлээ. Гэрэлд хүрээгүй байж магадгүй.")

# ---------------- MAIN ----------------
if __name__ == "__main__":
    print("light_x light_y initial_tx initial_ty гэж 4 тоо оруулна уу (ж: 5 3 0 0):")
    light_x, light_y, initial_tx, initial_ty = [int(i) for i in input().split()]

    thor = ThorAgent(initial_tx, initial_ty)
    light = Light(light_x, light_y)
    env = Environment(thor, light)
    env.run(max_steps=50)
