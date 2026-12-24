from datetime import datetime

from src.models.batch import Batch
from src.models.doi import Doi, Standard, Article, Conference, Grant, PostedContent, ReportWorkingPaper
from src.services.csv_functions import format_authors, read_json_cell, read_optional_cell, read_optional_int


class CreateRecords:
    def __init__(self) -> None:
        self.string = ""

    def create_batch(df, timestamp, doi_type='standard'):
        return Batch(
            doi_batch_id=timestamp,
            deposited_by=str(df["<depositor_name>"].iloc[0]),
            depositor_email=str(df["<email_address>"].iloc[0]),
            doi_type=doi_type,
            xml=None,
            approved=False,
            submitted=False,
            submitted_at=None,
            successful=False,
            created_by="",
            created_at=datetime.now(),
            updated_by="",
            updated_at=datetime.now(),
        )

    def create_doi():
        return Doi(
            doi="",
            doi_batch_id="",
            approver="",
            approver_email="",
            person_responsible="",
            person_responsible_email="",
            doi_type=None,
            status=None,
            successful=False,
            resource_url="",
            title="",
            created_by="",
            created_at=datetime.now(),
            updated_by="",
            updated_at=datetime.now(),
        )

    def create_standard(df, j, doi_value, publish_date):
        return Standard(
            doi=doi_value,
            resource_url=str(df["<resource>"][j]),
            published_date=publish_date,
            item_number=read_optional_int(df, j, "<item_number>"),
            publisher_place=str(df["<publisher_place>"][j]),
            std_designator=str(df["<std_designator>"][j]),
            standards_body_acronym=str(df["<standards_body_acronym>"][j]),
            depositor_name=str(df["<depositor_name>"].iloc[0]),
            registrant=str(df["<registrant>"].iloc[0]),
            publisher_name=str(df["<publisher_name>"][j]),
            standards_body_name=str(df["<standards_body_name>"][j]),
            organization=str(df["<organization>"][j]),
            title=str(df["<title>"][j]),
            abstract_title=read_optional_cell(df, j, "<abstract_title>"),
            abstract=read_optional_cell(df, j, "<abstract>"),
            authors=format_authors(read_optional_cell(df, j, "<contributors>")),
            email_address=str(df["<email_address>"].iloc[0]),
            batch_id=None,
            is_current=True,
        )

    def create_article():
        return Article(
            doi="",
            full_title="",
            abbrev_title="",
            issn="",
            coden="",
            publication_date=datetime.now(),
            journal_volume=0,
            journal_issue=0,
            article_title="",
            contributors=[],
            pages=0,
            resource="",
            batch_id=None,
        )

    def create_conference():
        return Conference(
            doi="",
            resource_url="",
            given_name="",
            surname="",
            conference_name="",
            conference_theme="",
            conference_acronym="",
            conference_sponsor="",
            conference_number=0,
            conference_location="",
            conference_start_date=datetime.now(),
            conference_end_date=datetime.now(),
            proceedings_title="",
            proceedings_subject="",
            publisher_name="",
            publisher_place="",
            publication_year=0,
            isbn="",
            timestamp=datetime.now(),
            resource="",
            batch_id=None,
        )

    def create_grant():
        return Grant(
            doi="",
            project_title="",
            recipients=[],
            description="",
            statement="",
            identifier="",
            award_amount=None,
            award_number=None,
            funding_amount=None,
            funder_name="",
            funder_id="",
            funding_scheme="",
            start_date=datetime.now(),
            end_date=datetime.now(),
            resource="",
            batch_id=None,
        )

    def create_posted_content(df, j, doi_value, posted_date, acceptance_date):
        return PostedContent(
            doi=doi_value,
            group_title=read_optional_cell(df, j, "<group_title>"),
            contributors=read_json_cell(df, j, "<contributors>", []),
            title=str(df["<title>"][j]),
            original_language_title=read_optional_cell(df, j, "<original_language_title>"),
            original_language_title_lang=read_optional_cell(df, j, "<original_language_title_lang>"),
            posted_content_type=read_optional_cell(df, j, "<posted_content_type>") or "preprint",
            posted_date=posted_date,
            acceptance_date=acceptance_date,
            institution=read_json_cell(df, j, "<institution>", {}),
            abstract_title=read_optional_cell(df, j, "<abstract_title>"),
            abstract=read_optional_cell(df, j, "<abstract>"),
            resource=str(df["<resource>"][j]),
            citations=read_json_cell(df, j, "<citations>", []),
            relations=read_json_cell(df, j, "<relations>", []),
            batch_id=None,
            is_current=True,
        )

    def create_report():
        return ReportWorkingPaper(
            doi="",
            contributors=[],
            title="",
            edition_number="",
            publication_date=datetime.now(),
            publisher_name="",
            publisher_place="",
            institution=[],
            report_number="",
            contract_number="",
            resource="",
            batch_id=None,
        )
