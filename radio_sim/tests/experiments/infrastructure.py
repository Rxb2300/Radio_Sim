import logging

from radio_sim.config import (
    Config,
    LoggingConfig,
    get_config,
    get_logging_config,
    setup_logging,
)

logger = logging.getLogger(__name__)


def main():
    cfg: Config = get_config()
    logging_cfg: LoggingConfig = get_logging_config()
    setup_logging(logging_cfg)

    logger.info("Global configuration loaded.")
    logger.info(f"\n{cfg}")

    logger.debug(f"Logging configuration: \n{logging_cfg}")

    logger.error("This is a test error message.")
    logger.warning("This is a test warning message.")


if __name__ == "__main__":
    logger.info("\n\t\t\t Starting radio_sim Experiments Infrastructure \n\n\n")
    main()
    logger.info("\n\t\t\t Finished radio_sim Experiments Infrastructure \n\n\n")
