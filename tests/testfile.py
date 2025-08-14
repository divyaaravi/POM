import pytest
from Actionable.actionables import Actions

class TstExecutor:

    def test_login(self):
        Actions().test_data()

tc=TstExecutor()
tc.test_login()
