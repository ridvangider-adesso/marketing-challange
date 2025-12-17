import logging
import pkgutil
from base_pipeline import Pipeline
from db_session import DBSession, get_db_location

def find_pipelines() -> list[Pipeline]:
    """
    Discover and return all Pipeline subclasses in the pipelines package.
    """
    import pipelines

    pipelines_list = []

    for _, module_name, _ in pkgutil.iter_modules(pipelines.__path__):
        module = __import__(f"pipelines.{module_name}", fromlist=[""])
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if isinstance(attr, type) and issubclass(attr, Pipeline) and attr is not Pipeline:
                pipelines_list.append(attr)

    return pipelines_list

def main():
    logger = logging.getLogger(__name__)
    db_path = get_db_location()
    session = DBSession(db_path)

    pipelines = list(find_pipelines())
    for pipeline_cls in pipelines:
        pl = pipeline_cls(session)
        logger.info(f"Executing [{pl.name}]")
        results = pl.execute_end2end()
        logger.info(f"Results")
        for check, result in results.items():
            logger.info(f"  {check}: {result}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
