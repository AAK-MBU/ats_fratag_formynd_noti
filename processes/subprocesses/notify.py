import datetime
import json

from mbu_rpa_core.database.connection import RPAConnection

from helpers import config, smtp_util
from helpers.process_constants import PROCESS_CONSTANTS


def format_notifications(case):
    """Bygger en HTML-oversigt for en sag med snarligt udløb.

    Args:
        sag: Dictionary med sagsdata.

    Returns:
        HTML som string.
    """

    slut_dato = case.get("SlutDato")
    slut_dato_date = datetime.datetime.strptime(slut_dato, "%d-%m-%Y").date()
    dage_til_udloeb = (slut_dato_date - datetime.date.today()).days

    html = f"""
    <html>
      <body style="font-family: Arial, sans-serif;">
        <h3>Sag med snarligt udløb</h3>
        <table border="1" cellpadding="6" cellspacing="0">
          <tr>
            <th align="left">Sags ID</th>
            <td>{case.get("SagId", "")}</td>
          </tr>
          <tr>
            <th align="left">Barn CPR</th>
            <td>{case.get("BarnCPR", "")}</td>
          </tr>
          <tr>
            <th align="left">Forælder 1 CPR</th>
            <td>{case.get("Foraeldre1CPR", "")}</td>
          </tr>
    """

    if case.get("Foraeldre2CPR"):
        html += f"""
          <tr>
            <th align="left">Forælder 2 CPR</th>
            <td>{case.get("Foraeldre2CPR")}</td>
          </tr>
        """

    html += f"""
          <tr>
            <th align="left">Udløbsdato</th>
            <td>{slut_dato} (om {dage_til_udloeb} dage)</td>
          </tr>
          <tr>
            <th align="left">Oprettet dato</th>
            <td>{case.get("StartDato")}</td>
          </tr>
          <tr>
            <th align="left">Oprettet af</th>
            <td>{case.get("OprettetAf", "Ukendt")}</td>
          </tr>
        </table>
      </body>
    </html>
    """

    return html.strip()


def notify_on_case_expiration(case):

    receiver = case["NotifyMail"]

    sender = PROCESS_CONSTANTS["e-mail_noreply"]

    email_body = format_notifications(case)

    email_subject = "Snarligt udløb på sag om fratagelse af forældremyndighed"

    smtp_util.send_email(
        receiver=receiver,
        sender=sender,
        subject=email_subject,
        body=email_body,
        smtp_server=PROCESS_CONSTANTS["smtp_server"],
        smtp_port=PROCESS_CONSTANTS["smtp_port"],
        html_body=True,
    )

    msg_json = json.dumps(
        {"receiver": receiver, "subject": email_subject, "body": email_body},
        ensure_ascii=False,
    )

    case_info = data_for_logging(case, msg_json)

    log_notification(case_info)


def data_for_logging(case, msg):
    case_info = {
        "SagId": (int, case["SagId"]),
        "NotifikationType": (str, "UDLOEB"),
        "SlutDato": (
            str,
            datetime.datetime.strptime(case["SlutDato"], "%d-%m-%Y").date(),
        ),
        "SourceSystem": (str, "PYTHON"),
        "SourceComponent": (str, "ats_fratag_formynd_noti"),
        "EventPayload": (str, msg),
    }

    return case_info


def log_notification(case_info):
    with RPAConnection(db_env=config.DB_ENV, commit=True) as rpa_conn:
        log_result = rpa_conn.execute_stored_procedure(
            stored_procedure="RPA.formynd.sp_LogSagNotifikation", params=case_info
        )

    print(log_result)
