from dataclasses import dataclass
from retriever.flow import io

@io
class GreeterInput:
    name: str = "World"

@io
class GreeterOutput:
    greeting: str = ""
