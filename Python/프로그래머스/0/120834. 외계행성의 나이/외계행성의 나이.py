DIGIT_TO_LETTER = str.maketrans("0123456789", "abcdefghij")

def solution(age):
    return str(age).translate(DIGIT_TO_LETTER)