"""coin_jar.py
This is where Coin Jar runs. It is responsible initializng all necessary classes,
greeting the user, creating the initial table, setting income and expense category
defaultsselection
"""

import sys

from database_manager import DatabaseManager
from getters import Getter
from printer import Printer
from visualizer import Visualizer


class CoinJar:
    """CoinJar class, responsible for running the program"""

    def __init__(self):
        """Initializes a database manager and a getter for a CoinJar"""
        self.dm = DatabaseManager()
        self.g = Getter()
        self.p = Printer()
        self.v = Visualizer()

    def run(self):
        """Runs the program"""
        self.p.print_greeting()
        self.dm.create_table()
        self.dm.set_category_defaults()
        self._user_selection()

    def _add(self, group):
        """Gets input data for a group and inserts it into the database"""
        valid_ids_names = self.dm.get_valid_category_ids_names(group=group)
        data = self.g.get_input_data(valid_ids_names, group=group)
        self.dm.insert_data(data, group=group)

    def _view(self, group):
        """Shows a pie chart of a group's data"""
        data = self.dm.select(group=group)
        self.v.pie_chart(data)

    def _delete(self, group):
        """Lets the user pick an entry from a group and deletes it"""
        id_set = self.dm.display_for_delete(group=group)
        delete_id = self.g.get_delete_selection(id_set)
        if delete_id is not None:
            self.dm.delete(delete_id, group=group)

    def _show_coin_jar(self):
        """Displays the total and shows a line graph of totals by date"""
        print(f"\nTotal in Coin Jar: {self.dm.get_total_savings()}\n")
        data = self.dm.get_line_data()
        self.v.line_graph(data)

    def _user_selection(self):
        """
        Prints the menu, gets user selection, and calls functions based on the
        user's choice
        """
        print(f"\nTotal in Coin Jar: {self.dm.get_total_savings()}\n")

        while True:
            self.p.print_menu()
            selection = input("\nPlease make a selection: ").strip()
            if selection == '1':
                # Enter Income data
                self._add("income")
            elif selection == '2':
                # Enter Expenses data
                self._add("expense")
            elif selection == '3':
                # View Income data
                self._view("income")
            elif selection == '4':
                # View Expenses data
                self._view("expense")
            elif selection == '5':
                # Delete income
                self._delete("income")
            elif selection == '6':
                # Delete expenses
                self._delete("expense")
            elif selection == '7':
                self._show_coin_jar()
            elif selection == '0':
                self.dm.close()
                sys.exit("\nGoodbye, and happy saving!")
            else:
                print("\nPlease enter a valid selection")


if __name__ == "__main__":
    cj = CoinJar()
    cj.run()
