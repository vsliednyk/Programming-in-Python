import argparse
import logging

from animal import Sheep, Wolf
from config import load_config
from logger import setup_logger
from save import save_alive, save_positions


DEFAULT_ROUNDS = 50
DEFAULT_SHEEP_COUNT = 15


def positive_int(number):
    number = int(number)
    if number > 0:
        return number
    raise argparse.ArgumentTypeError(f"{number} is not a positive integer")


def parse_arguments():
    parser = argparse.ArgumentParser(
        prog="Wolf-Sheep simulation",
        description="Simulation involving a wolf that tries "
        "to catch sheep scattered in a meadow",
    )
    parser.add_argument("-c", "--config", type=str, help="configuration file")

    log_choices = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    parser.add_argument(
        "-l", "--log", type=str, choices=log_choices, help="set the logging level"
    )

    parser.add_argument(
        "-r", "--rounds", type=positive_int, default=DEFAULT_ROUNDS, help="number of rounds"
    )

    parser.add_argument(
        "-s", "--sheep", type=positive_int, default=DEFAULT_SHEEP_COUNT, help="sheep amount"
    )

    parser.add_argument(
        "-w", "--wait", action="store_true", help="wait for input between rounds"
    )

    return parser.parse_args()


def simulate(config, amount_of_sheep, max_rounds, wait):
    position_history = []
    alive_history = []

    amount_alive = amount_of_sheep

    list_of_sheep = [
        Sheep(i, config["Sheep"]["InitPosLimit"], config["Sheep"]["MoveDist"])
        for i in range(amount_of_sheep)
    ]
    logging.info("All sheep initial positions were determined")

    wolf = Wolf((0, 0), config["Wolf"]["MoveDist"])
    round_index = 1

    logging.debug("Simulation has started")
    while round_index <= max_rounds and amount_alive > 0:
        logging.info("Round %d started", round_index)
        alive_sheep = [sheep for sheep in list_of_sheep if sheep.is_alive()]
        for sheep in alive_sheep:
            sheep.move_randomly()
        logging.info("All alive sheep moved")

        result = wolf.try_catching(list_of_sheep=alive_sheep)

        if result["result"] == "eaten":
            amount_alive -= 1

        show_round_summary(
            round_index,
            amount_alive,
            wolf.pos_x,
            wolf.pos_y,
            status=result["result"],
            sheep_id=result["sheep_id"],
        )

        position_history.append(
            {
                "round_no": round_index,
                "wolf_pos": (wolf.pos_x, wolf.pos_y),
                "sheep_pos": [
                    (sheep.pos_x, sheep.pos_y) if sheep.is_alive() else None
                    for sheep in list_of_sheep
                ],
            }
        )
        alive_history.append((round_index, amount_alive))

        save_positions(position_history=position_history)
        logging.debug("Positions saved to pos.json")

        save_alive(alive_history)
        logging.debug("Alive sheep counts saved to alive.csv")
        logging.info(
            "Round %d ended! Sheep alive: %d",
            round_index,
            amount_alive,
        )
        round_index += 1
        if wait:
            input("Press Enter to continue...")
    if amount_alive == 0:
        cause = "all sheep have been eaten"
    else:
        cause = "maximum number of rounds has been reached"
    logging.info("Simulation ended due to: %s", cause)


def show_round_summary(
    round_index, amount_alive, wpos_x, wpos_y, status, sheep_id
):
    print()
    print(f"=== Round no. {round_index} ===")
    print(f"Amount of sheep left: {amount_alive}")
    print(f"Wolf's position is: ({wpos_x:.3f}, {wpos_y:.3f})")

    if status == "eaten":
        print(f"Sheep {sheep_id} was eaten")
    elif status == "chasing":
        print(f"Wolf is chasing sheep {sheep_id}")
    else:
        print("No sheep in sight.")


def main():
    args = parse_arguments()
    setup_logger(args.log)
    config = load_config(args.config)

    simulate(config, args.sheep, args.rounds, args.wait)


if __name__ == "__main__":
    main()
