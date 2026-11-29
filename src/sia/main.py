#!/usr/bin/env python
from datetime import datetime
import os
import shutil

from pathlib import Path
from pydantic import BaseModel

from crewai.flow import Flow, listen, start

from sia.crews.writers.backstory_writers import build_backstory_writers
from sia.crews.writers.subject_writers import build_subject_writers


class WorkState(BaseModel):
    language: str = os.getenv("SIA_LANGUAGE", "English")
    word_count: int = int(os.getenv("SIA_WORD_COUNT", 2000))
    writers_count: int = int(os.getenv("SIA_WRITERS_COUNT", 3))

class SIAFlow(Flow[WorkState]):

    @start()
    def setup_work(self, crewai_trigger_payload: dict | None = None):
        print("Starting SIA Flow")
        if crewai_trigger_payload:
            self.state.language = crewai_trigger_payload.get('language', WorkState.language)
            self.state.word_count = crewai_trigger_payload.get('word_count', WorkState.word_count)
            self.state.writers_count = crewai_trigger_payload.get('writers_count', WorkState.writers_count)
            print(f"Using trigger payload: {crewai_trigger_payload}")
        print(f"Language: {self.state.language}")
        print(f"Word count: {self.state.word_count}")
        print(f"Number of Writers: {self.state.writers_count}")

    @listen(setup_work)
    def create_writers(self):
        print("Creating writers backstories")
        result = (
            build_backstory_writers(self.state.writers_count)
            .crew()
            .kickoff(inputs={"writers_count": self.state.writers_count})
        )
        print("Writers backstories created")

    @listen(create_writers)
    def create_subject(self):
        print("Creating subject")
        result = (
            build_subject_writers(self.state.writers_count)
            .crew()
            .kickoff(inputs={"writers_count": self.state.writers_count})
        )
        print("Subject created")

    @listen(create_subject)
    def create_outline(self):
        print("Creating story outline")

    @listen(create_outline)
    def create_characters(self):
        print("Creating characters")

    @listen(create_characters)
    def create_locations(self):
        print("Creating locations")

    @listen(create_locations)
    def create_style(self):
        print("Creating style reference")

    @listen(create_style)
    def write_story(self):
        print("Writing story")

    @listen(write_story)
    def review_story(self):
        print("Reviewing story")

    @listen(review_story)
    def archive_results(self):
        print("Archiving results")
        # Move the whole forms directory to an archive location with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_dir = Path(f"archive/{timestamp}")
        shutil.move("forms", archive_dir)
        print(f"Archived forms to {archive_dir}")

def kickoff():
    sia_flow = SIAFlow()
    sia_flow.kickoff()
    sia_flow.kickoff_async


def plot():
    sia_flow = SIAFlow()
    sia_flow.plot()


def run_with_trigger():
    """
    Run the flow with trigger payload.
    """
    import json
    import sys

    # Get trigger payload from command line argument
    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    # Create flow and kickoff with trigger payload
    # The @start() methods will automatically receive crewai_trigger_payload parameter
    sia_flow = SIAFlow()

    try:
        result = sia_flow.kickoff({"crewai_trigger_payload": trigger_payload})
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the flow with trigger: {e}")


if __name__ == "__main__":
    kickoff()
