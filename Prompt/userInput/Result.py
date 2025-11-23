from .resultflags import ResultFlags

class UserInputResult:
    def __init__(self, result: str|int, flags: int):
        self.result = result
        self.flags = flags

class SingularCharResult(UserInputResult):
    def __init__(self, result: str):
        super().__init__(result, ResultFlags.IS_SINGULAR_CHAR | ResultFlags.IS_STRING)

class IntResult(UserInputResult):
    def __init__(self, result: int, is_one_digit: bool):
        super().__init__(result, ResultFlags.IS_INT | (ResultFlags.IS_ONE_DIGIT if is_one_digit else 0))