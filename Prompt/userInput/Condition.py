from .conditionflags import ConditionFlags

class InputCondition:
    def __init__(self, flag_number: int):
        self.flag_number = flag_number

class StringCondition(InputCondition):
    def __init__(self):
        super().__init__(ConditionFlags.ANY_CHAR_AMOUNT_EXPECTED)
 
class CharCondition(InputCondition):
    def __init__(self, expected_char: str = "_"):
        super().__init__(ConditionFlags.ONE_CHAR_AMOUNT_EXPECTED)
        self.expected_char = expected_char

class NumberCondition(InputCondition):
    def __init__(self, min_number: int, max_number: int):
        super().__init__(ConditionFlags.ONE_DIGIT_NUMBER_EXPECTED if 0 <= max_number <= 9 and 0 <= min_number <= 9 and max_number >= min_number else ConditionFlags.ANY_DIGIT_NUMBER_EXPECTED)
        self.min_number = min_number
        self.max_number = max_number

class OneDigitCondition(NumberCondition):
    def __init__(self):
        super().__init__(0, 9)