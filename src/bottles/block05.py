class Bottles:
    def song(self):
        return self.verses(99, 0)

    def verses(self, upper, lower):
        verse_numbers = list(reversed(range(lower, upper + 1)))
        return "\n".join([self.verse(i) for i in verse_numbers])

    def verse(self, number):
        return (
            f"{self.quantity(number).capitalize()} {self.container(number)} of beer on the wall, "
            f"{self.quantity(number)} {self.container(number)} of beer."
            f"\n{self.action(number)}, "
            f"{self.quantity(self.successor(number))} {self.container(self.successor(number))} of beer on the wall."
            "\n"
        )

    def action(self, number):
        if number == 0:
            return "Go to the store and buy some more"
        else:
            return f"Take {self.pronoun(number)} down and pass it around"

    def container(self, number):
        if number == 1:
            return "bottle"
        else:
            return "bottles"

    def pronoun(self, number):
        if number == 1:
            return "it"
        else:
            return "one"

    def successor(self, number):
        if number == 0:
            return 99
        else:
            return number - 1

    def quantity(self, number):
        if number == 0:
            return "no more"
        else:
            return f"{number}"
