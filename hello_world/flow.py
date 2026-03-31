from retriever import Flow
from hello_world.types import GreeterInput, GreeterOutput


class GreeterFlow(Flow[GreeterInput, GreeterOutput]):
    def __init__(self, prefix: str = "Hello"):
        self.prefix = prefix

    def run(self, input: GreeterInput) -> GreeterOutput:
        return GreeterOutput(greeting=f"{self.prefix}, {input.name}!")

