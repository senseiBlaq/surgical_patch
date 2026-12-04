import pytest
from engine import BankAccount 


@pytest.fixture
def sample_account() -> BankAccount:
    return BankAccount ("Joe","Treasure","00000419",89.90)


    
def test_deposit_increase_balance(sample_account):
    sample_account.deposit(78.00)
    assert sample_account.balance == pytest.approx(167.90)
    
def test_withdraw_decrease_balance(sample_account):
    sample_account.withdraw(9.00)
    assert sample_account.balance == pytest.approx(80.90)

def test_exact_balance_withdrawal(sample_account):
    sample_account.withdraw(89.90)
    assert sample_account.balance == 0.00
    
def test_negative_withdraw_guard(sample_account):
    with pytest.raises(ValueError):
        sample_account.withdraw(-5.00)
    assert sample_account.balance == 89.90
    
def test_zero_value_boundary_withdraw(sample_account):
    with pytest.raises(ValueError):
        sample_account.withdraw(0.00)
    assert sample_account.balance == 89.90
        
def test_zero_value_boundary_deposit(sample_account):
    with pytest.raises(ValueError):
        sample_account.deposit(0.00)
    assert sample_account.balance == 89.90
        
def test_overdraft_raise_value_error(sample_account):
    with pytest.raises(ValueError):
        sample_account.withdraw(90.00)
        
def test_negative_initial_balance_raise_value_error():
    with pytest.raises(ValueError):
        BankAccount("Joe", "Doe", "00000419", -10)
        
def test_class_counter():
    intial_count = BankAccount.total_accounts #gets the total number of accounts before summy account creation 
    
    dummy_accounts = [
        {"first": "Jane", "last": "Doe", "account_num": "000101", "balance": 150.0},
        {"first": "John", "last": "Smith", "account_num": "000102", "balance": 0.0},
        {"first": "Alex", "last": "Taylor", "account_num": "000103", "balance": 2500.50},
    ]  
    
    for account in dummy_accounts:
        # first, last, acc_num, balance = account.values()
        # BankAccount(first, last, acc_num, balance)
        
        (BankAccount(**account)) #unpack by keyboard names 
    
    assert BankAccount.total_accounts == len(dummy_accounts) + intial_count
        
