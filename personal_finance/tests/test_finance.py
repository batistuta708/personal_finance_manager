from personal_finance.managers.account_manager import AccountManager



def test_create_account():
    m = AccountManager()
    acc = m.create("A1", "Wallet", "cash", "HUF")
    assert acc.id == "A1"


def test_list_accounts():
    m = AccountManager()
    m.create("A1", "Wallet", "cash", "HUF")
    assert len(m.list_all()) == 1


def test_delete_account():
    m = AccountManager()
    m.create("A1", "Wallet", "cash", "HUF")
    m.delete("A1")
    assert len(m.list_all()) == 0
