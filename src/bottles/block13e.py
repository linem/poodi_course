class Bottles:
    def song(self):
        return self.verses(99, 0)

    def verses(self, upper, lower):
        return "\n".join([self.verse(i) for i in range(upper, lower - 1, -1)])

    def verse(self, number):
        bottle_number = BottleNumber(number)

        return (
            f"{bottle_number} of beer on the wall, ".capitalize()
            + f"{bottle_number} of beer.\n"
            + f"{bottle_number.action()}, "
            + f"{bottle_number.successor()} of beer on the wall.\n"
        )


class BottleNumber:
    _registry = []

    # auto-registering candidates
    def __init_subclass__(cls):
        """Automatically register subclasses"""
        super().__init_subclass__()
        BottleNumber._registry.insert(0, cls)

    def __new__(cls, number):
        for candidate in cls._registry:
            if candidate.handles(number):
                return super().__new__(candidate)

    def __init__(self, number):
        print(f"initing bottlenumber class {self.__class__}")
        self.number = number

    def __repr__(self):
        return f"{self.quantity()} {self.container()}"

    @staticmethod
    def handles(number):
        return True

    def container(self):
        return "bottles"

    def pronoun(self):
        return "one"

    def quantity(self):
        return str(self.number)

    def action(self):
        return f"Take {self.pronoun()} down and pass it around"

    def successor(self):
        return BottleNumber(self.number - 1)


class BottleNumber0(BottleNumber):
    @staticmethod
    def handles(number):
        return number == 0

    def quantity(self):
        return "no more"

    def action(self):
        return "Go to the store and buy some more"

    def successor(self):
        return BottleNumber(99)


class BottleNumber1(BottleNumber):
    @staticmethod
    def handles(number):
        return number == 1

    def container(self):
        return "bottle"

    def pronoun(self):
        return "it"


class BottleNumber6(BottleNumber):
    @staticmethod
    def handles(number):
        return number == 6

    def container(self):
        return "six-pack"

    def quantity(self):
        return "1"
