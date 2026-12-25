from moduls import Base, Drone, engine
import random

Base.metadata.create_all(engine)

print("Table drones has been created.")

name = ["Scout", "Racer", "MK-?", "EXPlorer", "Rob"]
mission = ["Explore Mars", "Collect samples", "Clear the surface", "Fix the light panels", "Destroy trash"]

for i in range(1, 11):
    b = random.randint(0, 100)

    drone = Drone(
        id=i,
        name=random.choice(name),
        battery=b,
        mission=random.choice(mission)
    )

    print(f"Drone №{drone.id}'s certificate:")
    print(f"Name: {drone.name}")
    print(f"Battery: {drone.battery}")
    print(f"Mission: {drone.mission}")
    print()