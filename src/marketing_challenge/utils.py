import json
import marketing_challenge.constants as constants

def read_config(config_path: constants.Path = constants.DEFAULT_CONFIG_PATH) -> dict:
    """
    Read configuration from a JSON file.
    
    :param config_path: Path to the configuration file
    :type config_path: Path
    :return: Configuration as a dictionary
    :rtype: dict
    """
    if not config_path.exists():
        raise RuntimeError(f"Configuration file {config_path} does not exist.")

    with open(config_path, 'r') as f:
        config = json.load(f)

    return config