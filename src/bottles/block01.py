class Bottles:
    def song(self):
        return self.verses(99, 0)

    def verses(self, upper, lower):
        verse_numbers = list(reversed(range(lower, upper + 1)))
        return "\n".join([self.verse(i) for i in verse_numbers])

    def verse(self, number):
        match number:
            case 0:
                return (
                    "No more bottles of beer on the wall, no more bottles of beer."
                    "\nGo to the store and buy some more, 99 bottles of beer on the wall."
                    "\n"
                )
            case 1:
                return (
                    "1 bottle of beer on the wall, 1 bottle of beer."
                    "\nTake it down and pass it around, no more bottles of beer on the wall."
                    "\n"
                )

            case 2:
                return (
                    "2 bottles of beer on the wall, 2 bottles of beer."
                    "\nTake one down and pass it around, 1 bottle of beer on the wall."
                    "\n"
                )
            case _:
                return (
                    f"{number} bottles of beer on the wall, {number} bottles of beer."
                    f"\nTake one down and pass it around, {number - 1} bottles of beer on the wall."
                    "\n"
                )
