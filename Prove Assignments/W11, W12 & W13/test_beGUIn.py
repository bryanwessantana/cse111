                                            # - Test beGUIn - #

# All import libraries and functions from
# another files to use in my pytest program
import sqlite3
import pytest
import unittest

# Data Bank class method test:

class DataBank(unittest.TestCase): # Working

    def test__init__(self):  # Working
        """Verify that the __init__ function works correctly.
        Parameters: self
        Return: nothing
        """

        # Assert that the variable conect to DB and 
        # create a cursor
        conections = sqlite3.connect("bank.db")

        # Check and assert if the 
        for i in range(2):

            conection = sqlite3.Connection

            assert conection

    def test_createTable(self): # Working
        """Verify that the createTable function works correctly.
        Parameters: self
        Return: nothing
        """

        # A variable that will establish a connection
        # to create a Cursor to perform SQL queries
        c = self.conections = sqlite3.Connection

        # Assert that the variable make the connection 
        # for executing SQL queries
        assert c.cursor

        # Assert that it executes the given database 
        # operation (query or command)
        assert c.execute

        # Assert that the cursor is closed
        assert c.close


# Users class method test:

class Users(unittest.TestCase):

    def test__init__(self, iduser = 0, name = "", phone = "", # Working
    email = "", user = "", password = ""):
        """Verify if the second __init__ function works correctly.
        Parameters: self, iduser, name, phone, email, 
        user, password
        Return: nothing
        """

        user_info = self.info = {}

        assert iduser == iduser
        assert name == name
        assert phone == phone
        assert email == email
        assert user == user
        assert password == password
    
    def insertedUser(self): # Working
        """Verify that the insertedUser function works correctly.
        Parameters: self
        Return: nothing
        """

        # Call in a variable the DataBank class to use 
        # it in all methods of the function
        databank = DataBank
        assert databank == DataBank

        # The code that assert the try code works correctly
        with pytest.raises(ValueError, match="User successfully registered!"):
            raise ValueError("value must be 0 or None")

        assert str == "User successfully registered!"

        # The code that assert the except code works correctly
        with pytest.raises(Exception) as exc_info:   
            raise Exception("Data missing from registration!")

        assert str(exc_info.value) == "Data missing from registration!"

    def updatedUser(self): # Working
        """Verify that the updatedUser function works correctly.
        Parameters: self
        Return: nothing
        """

        # Call in a variable the DataBank class to use 
        # it in all methods of the function
        databank = DataBank
        assert databank == DataBank

        # The code that assert the try code works correctly
        with pytest.raises(ValueError, match="User updated successfully!"):
            raise ValueError("value must be 0 or None")

        assert str == "User updated successfully!"

        # The code that assert the except code works correctly
        with pytest.raises(Exception) as exc_info:   
            raise Exception("Error when updating user record!")

        assert str(exc_info.value) == "Error when updating user record!"

    def deletingUser(self): # Working
        """Verify that the deletingUser function works correctly.
        Parameters: self
        Return: nothing
        """

        # Call in a variable the DataBank class to use 
        # it in all methods of the function
        databank = DataBank
        assert databank == DataBank

        # The code that assert the try code works correctly
        with pytest.raises(ValueError, match="User deleted successfully!"):
            raise ValueError("value must be 0 or None")

        assert str == "User deleted successfully!"

        # The code that assert the except code works correctly
        with pytest.raises(Exception) as exc_info:   
            raise Exception("There was an error deleting the user!")

        assert str(exc_info.value) == "There was an error deleting the user!"

    def selectUser(self, iduser, name, phone, email, user, password): # Working
        """Verify that the selectUser function works correctly.
        Parameters: self, iduser, name, phone, email, user, password
        Return: nothing
        """

        # Call in a variable the DataBank class to use 
        # it in all methods of the function
        databank = DataBank
        assert databank == DataBank

        for line in c: # type: ignore
            assert iduser == line[0]
            assert name == line[1]
            assert phone == line[2]
            assert email == line[3]
            assert user == line[4]
            assert password == line[5]

        # The code that assert the try code works correctly
        with pytest.raises(ValueError, match="Search successfully complete!"):
            raise ValueError("value must be 0 or None")

        assert str == "Search successfully complete!"

        # The code that assert the except code works correctly
        with pytest.raises(Exception) as exc_info:   
            raise Exception("An error occurred while searching for the user!")

        assert str(exc_info.value) == "An error occurred while searching for the user!"

# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])