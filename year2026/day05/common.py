from abc import abstractmethod
import re


class Operator:
    @classmethod
    @abstractmethod
    def pattern(cls) -> str:
        pass

    @abstractmethod
    def exec(self, state: int) -> int:
        pass


class Add(Operator):
    def __init__(self, value: str):
        self.value = int(re.findall(Add.pattern(), value)[0][0])

    @classmethod
    def pattern(cls):
        return r"\[(\d+)]"

    def exec(self, state: int) -> int:
        if state == 0:
            return self.value
        return int(str(state) + str(self.value))


class Mul(Operator):
    def __init__(self, value: str):
        self.value = int(re.findall(Mul.pattern(), value)[0][0])

    @classmethod
    def pattern(cls):
        return r"\[\*(\d+)]"

    def exec(self, state: int) -> int:
        return state * self.value


class Div(Operator):
    def __init__(self, value: str):
        self.value = int(re.findall(Div.pattern(), value)[0][0])

    @classmethod
    def pattern(cls):
        return r"\[/(\d+)]"

    def exec(self, state: int) -> int:
        return state // self.value


class Replace(Operator):
    def __init__(self, value: str):
        match = re.findall(Replace.pattern(), value)[0]
        self.a = match[0]
        self.b = match[1]

    @classmethod
    def pattern(cls):
        return r"\[(\d+)->(\d+)]"

    def exec(self, state: int) -> int:
        return int(str(state).replace(self.a, self.b))


class Oct(Operator):
    def __init__(self, _):
        super().__init__()

    @classmethod
    def pattern(cls):
        return r"\[oct]"

    def exec(self, state: int) -> int:
        return int(oct(state)[2:])


class Bksp(Operator):
    def __init__(self, _):
        super().__init__()

    @classmethod
    def pattern(cls):
        return r"\[bksp]"

    def exec(self, state: int) -> int:
        if state == 0 or len(str(state)) <= 1:
            return 0
        return int(str(state)[:-1])


operators: list[type[Operator]] = [Add, Mul, Div, Replace, Oct, Bksp]


def create_operator(value: str) -> Operator:
    for operator in operators:
        if re.match(operator.pattern(), value):
            return operator(value)


def parse(data: list[str]) -> list[Operator]:
    return [create_operator(item) for item in data[0].split()]
