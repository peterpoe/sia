import glob
import random
from pathlib import Path

from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

writerLLM = LLM(model="anthropic/claude-sonnet-4-5", temperature=0.9)
composerLLM = LLM(model="anthropic/claude-opus-4-6", temperature=0.5)

@CrewBase
class BackstoryWriters():
    """Backstory Writers crew AKA The Recursive"""

    agents: List[BaseAgent]
    tasks: List[Task]
    writers_count: int = 3

    def _load_previous_backstories(self, max_samples: int = 10) -> str:
        """Load a random sample of archived backstories to use as anti-repetition examples.

        Each call returns a different random selection and ordering, so that
        parallel writer tasks receive different anti-examples.
        """
        archive_files = glob.glob("archive/*/backstories/*.md")
        if not archive_files:
            return "None yet — you have total freedom."

        sample_size = min(max_samples, len(archive_files))
        sampled = random.sample(archive_files, sample_size)
        random.shuffle(sampled)

        snippets = []
        for path in sampled:
            try:
                lines = Path(path).read_text(encoding="utf-8").splitlines()
                text = "\n".join(lines[2:])[:random.randint(200, 240)]  # skip header + blank line
                snippets.append(text.strip())
            except OSError:
                continue

        return "\n---\n".join(snippets) if snippets else "None yet — you have total freedom."

    @agent
    def writer(self) -> Agent:
        return Agent(
            config=self.agents_config['writer'], # type: ignore[index]
            llm=writerLLM,
            verbose=True
        )

    @agent
    def composer(self) -> Agent:
        return Agent(
            config=self.agents_config['composer'], # type: ignore[index]
            llm=composerLLM,
            verbose=True,
            reasoning=True
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Writers crew"""
        writing_tasks = [
            Task(
                config={
                    **self.tasks_config['invent_writer_backstory'], # type: ignore[index]
                    'description': self.tasks_config['invent_writer_backstory']['description'].format(  # type: ignore[index]
                        previous_backstories=self._load_previous_backstories(),
                    ),
                },
                output_file=f"forms/writer_{i+1}_backstory.md",
            )
            for i in range(self.writers_count)
        ]

        merge_task = Task(
            config=self.tasks_config['story_card_merge_task'], # type: ignore[index]
            context=writing_tasks,
            output_file="forms/writer_backstory.md"
        )

        return Crew(
            agents=self.agents,
            tasks=[*writing_tasks, merge_task],
            process=Process.sequential,
            verbose=True,
        )


def build_backstory_writers(writers_count: int) -> "BackstoryWriters":
    writers = BackstoryWriters()
    setattr(writers, "writers_count", writers_count)
    return writers
