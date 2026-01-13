class Print:
    print_on = True

    @staticmethod
    def set_print_on(print):
        Print.print_on = print

    @staticmethod
    def conditional_print(statement, end=""):
        if Print.print_on:
            print(statement, end)