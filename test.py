import typing

from flytekit import task, workflow


class Dog:
    def __init__(self, name):
        self.name = name


@task
def greet(name: str) -> typing.Dict[str, Dog]:
    dog = Dog(name)
    return {"dog": dog}


@task
def add_question(greeting: typing.Dict[str, Dog]) -> str:
    return f"{greeting['dog'].name} How are you?"


@workflow
def welcome(name: str) -> str:
    greeting = greet(name=name)
    return add_question(greeting=greeting)


if __name__ == "__main__":
    ...
    print(welcome(name="Kevin"))
