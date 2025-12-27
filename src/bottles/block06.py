class Bottles:
    def song(self):
        return self.verses(99, 0)

    def verses(self, upper, lower):
        return "\n".join([self.verse(i) for i in range(upper, lower - 1, -1)])

    def verse(self, number):
        return (
            f"{self.quantity(number).capitalize()} {self.container(number)} of beer on the wall, "
            f"{self.quantity(number)} {self.container(number)} of beer.\n"
            f"{self.action(number)}, "
            f"{self.quantity(self.successor(number))} {self.container(number - 1)} of beer on the wall.\n"
        )

    def container(self, number):
        return BottlesNumber(number).container()

    def quantity(self, number):
        return BottlesNumber(number).quantity()

    def action(self, number):
        return BottlesNumber(number).action()

    def successor(self, number):
        return BottlesNumber(number).successor()


class BottlesNumber:
    def __init__(self, number):
        self.number = number

    def container(self):
        if self.number == 1:
            return "bottle"
        else:
            return "bottles"

    def pronoun(self):
        if self.number == 1:
            return "it"
        else:
            return "one"

    def quantity(self):
        if self.number == 0:
            return "no more"
        else:
            return str(self.number)

    def action(self):
        if self.number == 0:
            return "Go to the store and buy some more"
        else:
            return f"Take {self.pronoun()} down and pass it around"

    def successor(self):
        if self.number == 0:
            return 99
        else:
            return self.number - 1
