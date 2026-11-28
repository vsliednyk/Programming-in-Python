import logging
import random
from math import sqrt


class Animal:
    pos_x: float | int
    pos_y: float | int
    step: float | int

    def __init__(
        self, position: tuple[float | int, float | int], step_size: float | int
    ):
        self.pos_x, self.pos_y = position
        self.step = step_size

    def move(self, pos_x, pos_y):
        self.pos_x = pos_x
        self.pos_y = pos_y


class Sheep(Animal):
    DIRECTIONS = ("north", "south", "east", "west")

    _alive: bool
    sheep_id: int

    def __init__(self, sheep_id: int, init_position_limit: float, step_size: float):
        self._alive = True
        self.sheep_id = sheep_id
        position_x = random.uniform(-init_position_limit, init_position_limit)
        position_y = random.uniform(-init_position_limit, init_position_limit)
        super().__init__(position=(position_x, position_y), step_size=step_size)
        logging.debug(
            "Sheep %d initial position: (%s, %s)",
            self.sheep_id,
            self.pos_x,
            self.pos_y,
        )

    def move_randomly(self):
        direction = random.choice(self.DIRECTIONS)

        logging.debug(
            "Sheep %d direction choice is: %s",
            self.sheep_id,
            direction,
        )
        
        new_position_x = self.pos_x
        new_position_y = self.pos_y

        if direction == "north":
            new_position_y += self.step
        elif direction == "south":
            new_position_y -= self.step
        elif direction == "east":
            new_position_x += self.step
        elif direction == "west":
            new_position_x -= self.step

        self.move(new_position_x, new_position_y)
        logging.debug(
            "Sheep %d moved to new position: (%s, %s)",
            self.sheep_id,
            self.pos_x,
            self.pos_y,
        )

        return direction


    def is_alive(self):
        return self._alive

    def set_killed(self):
        self._alive = False


class Wolf(Animal):
    def find_closest_sheep(self, list_of_sheep: list[Sheep]):
        logging.debug("Entering finding closest shep function")
        wolf_x, wolf_y = self.pos_x, self.pos_y
        closest_index: int | None = None
        min_dist_squared = float("inf")
        min_diff_x = 0
        min_diff_y = 0

        for i, sheep in enumerate(list_of_sheep):
            diff_x = sheep.pos_x - wolf_x
            diff_y = sheep.pos_y - wolf_y
            distance_squared = diff_x * diff_x + diff_y * diff_y

            if distance_squared < min_dist_squared:
                min_diff_x = diff_x
                min_diff_y = diff_y
                min_dist_squared = distance_squared
                closest_index = i
                
        return closest_index, min_dist_squared, min_diff_x, min_diff_y

    def catch_action(self, sheep: Sheep):
        logging.info("Wolf moved")
        self.move(sheep.pos_x, sheep.pos_y)
        logging.debug(
            "New wolf position is: (%s, %s)",
            self.pos_x,
            self.pos_y,
        )
        sheep.set_killed()

    def catch_attempt(self, min_dist_squared, min_diff_x, min_diff_y, sheep):
        logging.debug("Attempting to catch a sheep")
        closest_sheep_id = sheep.sheep_id
        if min_dist_squared <= self.step * self.step:
            self.catch_action(sheep=sheep)
            logging.info("Sheep got caught! sheep_id: %d", closest_sheep_id)
            return {"result": "eaten", "sheep_id": closest_sheep_id}
        logging.debug(
            "Moving towards the closest sheep. sheep_id: %s",
            closest_sheep_id,
        )
        self.move_towards(min_diff_x, min_diff_y, sqrt(min_dist_squared))
        return {"result": "chasing", "sheep_id": closest_sheep_id}

    def try_catching(self, list_of_sheep: list[Sheep]):
        if not list_of_sheep:
            logging.critical("No sheep parsed")
            return {"result": "ERROR: No sheep parsed", "sheep_id": -404}

        closest_index, min_dist_squared, min_diff_x, min_diff_y = (
            self.find_closest_sheep(list_of_sheep=list_of_sheep)
        )

        if closest_index is None:
            return {
                "result": "ERROR: Didn't find closest sheep index",
                "sheep_id": None,
            }
        
        sheep_to_catch = list_of_sheep[closest_index]
        logging.debug(
            "Wolf determined closest sheep: %d at distance %s",
            sheep_to_catch.sheep_id,
            sqrt(min_dist_squared),
        )
        
        return self.catch_attempt(
            min_dist_squared=min_dist_squared,
            min_diff_x=min_diff_x,
            min_diff_y=min_diff_y,
            sheep=sheep_to_catch,
        )

    def move_towards(self, diff_x, diff_y, distance):
        
        vec_x = diff_x / distance
        vec_y = diff_y / distance
        self.move(
            pos_x=(self.pos_x + vec_x * self.step),
            pos_y=(self.pos_y + vec_y * self.step),
        )