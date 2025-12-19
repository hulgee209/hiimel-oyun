import random

FEATURES = ["food", "bed", "toy", "empty"]

class Dog:
    def __init__(self, life=3):
        self.life = life
        self.ate = False
        self.rested = False

    def perceive(self, room):
        return room

    def act(self, percept):
        if percept == "food":
            self.ate = True
            self.life += 1              # ⭐ урамшуулал
            return "EAT (+life)"

        elif percept == "bed":
            if self.ate:
                self.rested = True
                self.life += 1          # ⭐ амралт
                return "SLEEP (+life)"
            else:
                return "SLEEP (hungry)"

        elif percept == "toy":
            if not self.ate and random.random() < 0.5:
                self.life -= 1          # ⭐ заримдаа л хасна
                return "PLAY (-life)"
            return "PLAY"

        else:  # empty
            self.life -= 1
            return "WANDER (-life)"

class Environment:
    def __init__(self, rooms):
        self.rooms = rooms

    def run(self, agent: Dog):
        print("Rooms:", self.rooms)
        print(f"Start: life={agent.life}\n")

        for i, room in enumerate(self.rooms, start=1):
            action = agent.act(agent.perceive(room))
            agent.life = max(agent.life, 0)   # life сөрөг болгохгүй

            print(f"Step {i}: room={room:>5} | action={action:<15} | life={agent.life}")

            if agent.life == 0:
                print("\n❌ Нохой ядраад унав")
                return

        print("\n✅ Дууслаа!")
        if agent.life >= 3 and agent.ate and agent.rested:
            print("🎉 САЙН ТӨГСГӨЛ: Нохой эрүүл, амарсан")
        elif agent.life > 0:
            print("🙂 ДУНД ТӨГСГӨЛ: Нохой амьд")
        else:
            print("❌ МУУ ТӨГСГӨЛ")

# ---------------- MAIN ----------------
if __name__ == "__main__":
    # Random орчин (илүү тэнцвэртэй болгов)
    FEATURES_BALANCED = ["food", "bed", "toy", "empty", "food"]
    rooms = [random.choice(FEATURES_BALANCED) for _ in range(5)]

    dog = Dog(life=3)
    env = Environment(rooms)
    env.run(dog)
