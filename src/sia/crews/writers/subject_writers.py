
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, crew, agent
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from pathlib import Path

writerLLM = LLM(model="anthropic/claude-sonnet-4-5", temperature=0.9)
composerLLM = LLM(model="anthropic/claude-opus-4-6", temperature=0.5)

@CrewBase
class SubjectWriters():
    """Subject Writers crew"""

    agents: List[BaseAgent]
    tasks: List[Task]
    writers_count: int = 3

    # Non usato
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
        """Creates the Subject Writers crew"""

        writers: List[Agent] = []
        for i in range(self.writers_count):
            backstory_path = Path(f"forms/writer_{i+1}_backstory.md")
            try:
                backstory = backstory_path.read_text(encoding="utf-8")
            except FileNotFoundError:
                backstory = ""
            writers.append(
                Agent(
                    role="Creative Writer",
                    goal="Fill up whatever form you are given with a story that is as creative and engaging as possible. The form will have a specific format, such as a story card with fields like \"title\", \"setting\", \"characters\", \"plot\", etc. You should fill in all the required fields with content that is coherent and consistent with the assignment. The story should be original and imaginative.",
                    backstory=backstory,
                    llm=writerLLM,
                    verbose=True
                )
            )

        writing_tasks = [
            Task(
                config=self.tasks_config['invent_subject'], # type: ignore[index]
                output_file=f"forms/writer_{i+1}_subject.md",
                agent=writers[i]
            )
            for i in range(self.writers_count)
        ]

        merge_task = Task(
            config=self.tasks_config['story_card_merge_task'], # type: ignore[index]
            context=writing_tasks,
            output_file="forms/subject.md"
        )

        return Crew(
            agents=[*writers, self.composer()], # type: ignore
            tasks=[*writing_tasks, merge_task],
            process=Process.sequential,
            verbose=True,
        )


def build_subject_writers(writers_count: int) -> "SubjectWriters":
    writers = SubjectWriters()
    setattr(writers, "writers_count", writers_count)
    return writers
