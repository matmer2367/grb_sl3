from typing import cast, List

from .Condition import *
from .Result import IntResult, SingularCharResult, UserInputResult
from .resultflags import ResultFlags

def recieve_user_input(conditions: List[InputCondition] = None, msg: str = ""):
    if conditions is None:
        conditions = []
    expected_chars = []
    number_range = [0,0]
    any_char_amount_input = False
    number_expected = False
    
    for c in conditions:
        if c.flag_number == ConditionFlags.ONE_CHAR_AMOUNT_EXPECTED:
            expected_chars.append(cast(CharCondition, c).expected_char.lower())

        elif c.flag_number == ConditionFlags.ANY_CHAR_AMOUNT_EXPECTED:
            any_char_amount_input = True
            
        elif c.flag_number == ConditionFlags.ONE_DIGIT_NUMBER_EXPECTED:
            number_range[0] = cast(NumberCondition, c).min_number
            number_range[1] = cast(NumberCondition, c).max_number
            number_expected = True
            
        elif c.flag_number == ConditionFlags.ANY_DIGIT_NUMBER_EXPECTED:
            number_range[0] = cast(NumberCondition, c).min_number
            number_range[1] = cast(NumberCondition, c).max_number
            number_expected = True
    
    input_result = input(msg)
    
    number_result = 0
    number_successfully_converted = False
    if number_expected:
        try:
            number_result = int(input_result)
            number_successfully_converted = True
        except:
            number_successfully_converted = False
            
    if number_successfully_converted and number_range[1] >= number_result >= number_range[0]:
        return UserInputResult(number_result, ResultFlags.IS_INT)
    
    if input_result.lower() in expected_chars:
        return UserInputResult(input_result.lower(), ResultFlags.IS_SINGULAR_CHAR | ResultFlags.IS_STRING)
    
    if any_char_amount_input:
        return UserInputResult(input_result, ResultFlags.IS_STRING)
    
    return UserInputResult("", ResultFlags.INVALID)