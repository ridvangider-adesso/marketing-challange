import logging
import pkgutil
from marketing_challenge.base_pipeline import Pipeline
from marketing_challenge.db_session import DBSession
import marketing_challenge.constants as constants
import marketing_challenge.utils as utils

def find_pipelines() -> list[Pipeline]:
    """
    Discover and return all Pipeline subclasses in the pipelines package.
    """
    import marketing_challenge.pipelines as pipelines

    pipelines_list = []

    for _, module_name, _ in pkgutil.iter_modules(pipelines.__path__):
        module = __import__(f"marketing_challenge.pipelines.{module_name}", fromlist=[""])
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if isinstance(attr, type) and issubclass(attr, Pipeline) and attr is not Pipeline:
                pipelines_list.append(attr)

    return pipelines_list

def main():
    config = utils.read_config()
    db_path = config.get("db_path", constants.DEFAULT_DB_PATH)
    log_level = config.get("logging", constants.DEFAULT_LOG_LEVEL)
    logging.getLogger().setLevel(log_level)
    
    session = DBSession(db_path)

    pipelines = list(find_pipelines())
    for pipeline_cls in pipelines:
        pl = pipeline_cls(session)
        pl.execute_end2end()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
