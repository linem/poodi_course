class Bottles:
    def song(self):
        return self.verses(99, 0)

    def verses(self, upper, lower):
        return "\n".join([self.verse(i) for i in range(upper, lower - 1, -1)])

    def verse(self, number):
        bottles_number = BottlesNumber(number)
        next_bottles_number = BottlesNumber(bottles_number.successor())

        return (
            f"{bottles_number.quantity().capitalize()} {bottles_number.container()} of beer on the wall, "
            f"{bottles_number.quantity()} {bottles_number.container()} of beer.\n"
            f"{bottles_number.action()}, "
            f"{next_bottles_number.quantity()} {next_bottles_number.container()} of beer on the wall.\n"
        )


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
