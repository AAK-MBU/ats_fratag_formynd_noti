import datetime
from datetime import date

from mbu_rpa_core.database.connection import RPAConnection

from helpers import config


def get_cases_to_notify() -> list | None:
    with RPAConnection(db_env=config.DB_ENV, commit=False) as rpa_conn:
        query = """
            SELECT
                *
            FROM
                [RPA].[formynd].[vw_SagerDerSkalNotificeres]
        """
        cases = rpa_conn.execute_query(query, return_dict=True)

    return cases
