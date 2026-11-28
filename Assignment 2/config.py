import configparser
import logging


DEFAULT_INIT_POSITION_LIMIT = 10.0
DEFAULT_SHEEP_MOVE_DISTANCE = 0.5
DEFAULT_WOLF_MOVE_DISTANCE = 1.0


def load_config(filename):
    if filename is None:
        default_config = {
            "Sheep": {
                "InitPosLimit": DEFAULT_INIT_POSITION_LIMIT,
                "MoveDist": DEFAULT_SHEEP_MOVE_DISTANCE,
            },
            "Wolf": {
                "MoveDist": DEFAULT_WOLF_MOVE_DISTANCE,
            },
        }

        logging.debug("Using default config: %s", default_config)
        return default_config

    config = configparser.ConfigParser()
    if not config.read(filename):
        logging.error("Configuration file does NOT exist: %s", filename)
        raise FileNotFoundError(f"Configuration file not found: {filename}")

    try:
        sheep_init_position_limit = config.getfloat("Sheep", "InitPosLimit")
        sheep_move_distance = config.getfloat("Sheep", "MoveDist")
        wolf_move_distance = config.getfloat("Wolf", "MoveDist")
    except (ValueError, configparser.Error) as error:
        logging.error("Invalid INI configuration: %s", error)
        raise ValueError("Invalid INI configuration") from error
    
    if (
        not 0 < sheep_init_position_limit < float("inf")
        or not 0 < sheep_move_distance < float("inf")
        or not 0 < wolf_move_distance < float("inf")
    ):
        logging.error("Invalid INI configuration: values must be positive and finite")
        raise ValueError("INI configuration values must be positive and finite")
    
    logging.debug(
        "Loaded config: Sheep InitPosLimit=%s, Sheep MoveDist=%s, Wolf MoveDist=%s",
        sheep_init_position_limit,
        sheep_move_distance,
        wolf_move_distance,
    )
    return {
        "Sheep": {
            "InitPosLimit": sheep_init_position_limit,
            "MoveDist": sheep_move_distance,
        },
        "Wolf": {
            "MoveDist": wolf_move_distance,
        },
    }
