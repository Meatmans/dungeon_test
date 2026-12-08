
import random
from game.render.terminal import TerminalRenderer
from game.core.world import World

def overlaps(a, b, gap =1):
    """a, b = (top, left, bottom, right); bottom and right are one past the room"""
    return (a[0] < b[2] + gap and b[0] < a[2] + gap and
            a[1] < b[3] + gap and b[1] < a [3] + gap)

dungeon = []
height = 50
width = 100

for _ in range(height):
    line = ["#" for _ in range(width)]
    dungeon.append(line)

test_world = World(width, height)
test_world.tiles = dungeon

rooms = []
amount_of_rooms = random.randint(3, 10)
attempts = 0

while len(rooms) < amount_of_rooms and attempts < 200:
    attempts += 1
    room_height = random.randint(3, 8)
    room_width = random.randint(4, 15)
    top = random.randint(1, height - room_height - 1)
    left = random.randint(1, width - room_width - 1)
    new_room = (top, left, top + room_height, left + room_width)

    if any(overlaps(new_room, old) for old in rooms):
        continue

    rooms.append(new_room)
    for row in range(new_room[0], new_room[2]):
        for col in range(new_room[1], new_room[3]):
            test_world.tiles[row][col] = "."


    
render = TerminalRenderer()
render.render(test_world)