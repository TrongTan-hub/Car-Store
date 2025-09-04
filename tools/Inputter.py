import re
class Inputter:
    def get_an_integer(self, prompt, err_prompt, lower_bound, upper_bound):
        while True:
            try:
                value = int(input(prompt))
                if lower_bound <= value <= upper_bound:
                    return value
                else:
                    raise ValueError(err_prompt)
            except ValueError:
                    print(err_prompt)
    def get_any_integer(self, prompt, err_prompt):
        while True:
            try:
                value = int(input(prompt))
                return value
            except ValueError:
                print(err_prompt)
    def get_string(self, prompt, err_prompt):
        while True:
            value = input(prompt)
            if value:
                return value
            else:
                print(err_prompt)
    def get_string_regex(self, prompt, err_prompt,regex):
        while True:
            value = input(prompt)
            if re.match(regex, value) is not None:
                return value
            else:
                print(err_prompt)
    def get_a_float(self, prompt, err_prompt, lower_bound, upper_bound):
        while True:
            try:
                value = float(input(prompt))
                if lower_bound <= value <= upper_bound:
                    return value
                else:
                    raise ValueError(err_prompt)
            except ValueError:
                    print(err_prompt)
    def get_float(self, prompt, err_prompt):
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print(err_prompt)
