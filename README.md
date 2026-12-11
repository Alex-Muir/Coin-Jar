# Coin Jar


## A Financial Tracker and Budgeting application written in Python

Coin Jar is a financial tracker and budgeting application written in Python with SQLite data persistence and category-based summaries and visualizations.


## What can Coin Jar do?

Currently Coin Jar can:
- Accept user financial data via keyboard input (income and expenses)
- Delete data in the event of an input mistake
- Store data in an organized SQLite database for data persistence
- Retrieve data via user selection
- track a running total of the user's savings
- Display summaries and visualizations of income and expense data

### Instructions
1. Clone the repository or download the zip (and extract it)
2. Navigate into the Coin-Jar folder

## Dependencies
- Python 3.6+
- Matplotlib
- PySide6

## Installing Dependencies

### Python
If you are using a Linux system there is a good chance that Python in already
installed. If it is not, you can install it via your distributions package 
manager, or from source with a tarball from the official Python [website](https://www.python.org/downloads/source/). To check if python is installed you can run:   
> python --version   

If installing on Windows or Mac you can use the installer found on Python's website
([Windows](https://www.python.org/downloads/windows/), [Mac](https://www.python.org/downloads/macos/)).
When installing on Windows be sure to select the option to add Python to your path in the installer

### Matplotlib and PySide6
For Linux, Windows, and Mac you may use Python's official tool for installing
and using python packages, pip. With Python already installed check to see if pip
is installed using:   
> pip --version   

If you get an error then pip needs to be installed. Instructions for installing 
pip for different operating systems can be found [here](https://pip.pypa.io/en/stable/installation/)

Before installing dependencies you may optionally create a virtual environment. This will prevent dependencies 
from being installed system wide.
> python -m venv name_of_venv

You can then activate the environment on Windows using:
> name_of_venv\Scripts\activate

And on Linux or MacOS using:
> source name_of_venv/bin/activate

Windows may complain that it is unable to run scripts. If that is the case you may need to 
[change the execution policy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-7.6) to create a virtual environment.
Open PowerShell as administrator and change your execution policy.

In the Coin-Jar folder there is a requirements.txt file. From within the folder, if pip is already installed, you can simply type: 
> pip install -r requirements.txt 

If pip is not installed or you would prefer to install the package in a different way, see below.

If installing Matplotlib on a linux system, it may be packaged by your distribution 
and in its official repository for install. If this is the case you can simply 
use your distributions pacakage manager.      

## Running Coin-Jar 
Navigate to the src folder within the Coin-Jar folder. To run Coin Jar type:
> python3 coin_jar.py

and press enter.

When opening Coin Jar you will be greeted with your coin jar total and a selection menu
![Screenshot of coin jar start up](images/start.png)

To add income select the respective number listed in the menu
![Screenshot of entering income](images/enter_income.png)

Here you will be prompted to enter some data: the date (optional), the amount, the sub-category of income, and a description (optional). This example shows two types of income being entered.

To view the data that was just entered select 'View Income'.
![Screenshot of viewing income](images/view_income.png)

A pie chart will appear and display the income type and what percentage of total income it makes up.

Expenses can be entered the same way with the same style of data entry to follow:
![Screenshot of entering expenses](images/enter_expense.png)

Like income, expenses also can be viewed with a pie chart visualizartion
![Screen shot of viewing expenses](images/view_expenses.png)

Should you need to delete an entry, simply select the relevant option, Here we will delete income
![Screenshot of deleting income](images/delete_income.png)

After adding all the income and expenses together and deleting an income entry the coin jar total has been updated, as well as the data and chart for income.
![Screenshot of undated total](images/updated_income_after_delete.png)

When there are numerous entries for income and expenses a line graph will be generated shouwing the total in the coin jar for each date where a transaction was entered.
![Screenshot of line graph](images/view_coin_jar.png)

## Running Tests
Coin Jar uses Pytest for testing. To install Pytest, from the root of the Coin_Jar folder type:
> pip install -r requirements-dev.txt

To run test navigate into the Coin Jar directory and run `pytest`. The output will display "PASSED" or "FAILED".
![Screenshot of testing output](images/testing.png)
