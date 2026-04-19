class MonkeyBanana:
    def __init__(self):
        self.monkey_pos = "A"
        self.box_pos = "C"
        self.banana_pos = "B"
        self.on_box = False
        self.has_banana = False

    def walk(self, pos):
        print(f"Monkey walks from {self.monkey_pos} to {pos}")
        self.monkey_pos = pos

    def push_box(self, pos):
        if self.monkey_pos == self.box_pos:
            print(f"Monkey pushes box from {self.box_pos} to {pos}")
            self.box_pos = pos
            self.monkey_pos = pos
        else:
            print("Monkey is not near the box!")

    def climb_box(self):
        if self.monkey_pos == self.box_pos:
            print("Monkey climbs the box")
            self.on_box = True
        else:
            print("Box is not here!")

    def grasp_banana(self):
        if self.on_box and self.monkey_pos == self.banana_pos:
            print("Monkey grasps the banana 🍌")
            self.has_banana = True
        else:
            print("Cannot reach banana!")

    def solve(self):
        print("\n--- Solving Monkey Banana Problem ---\n")

        # Step 1: Walk to box
        self.walk(self.box_pos)

        # Step 2: Push box under banana
        self.push_box(self.banana_pos)

        # Step 3: Climb box
        self.climb_box()

        # Step 4: Grasp banana
        self.grasp_banana()

        # Final result
        if self.has_banana:
            print("\n✅ Goal Achieved: Monkey got the banana!")
        else:
            print("\n❌ Goal Not Achieved")


# Run the program
problem = MonkeyBanana()
problem.solve()