from vigie import is_online

def test_is_online():
    assert is_online(200) == True
    assert is_online(404) == True
    assert is_online(500) == False
    assert is_online(503) == False

