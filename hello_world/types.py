from dataclasses import dataclass

@dataclass
class GreeterInput:
    name: str = "World"

@dataclass
class GreeterOutput:
    greeting: str = ""

