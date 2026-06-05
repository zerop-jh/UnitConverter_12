"""InputParser — 입력 문자열 파싱·검증."""


class InputParser:
    """'meter:2.5', '1 cubit = 0.4572 meter' 등 파싱."""

    def parse_conversion_input(self, text: str):
        ...

    def parse_registration_input(self, text: str):
        ...
