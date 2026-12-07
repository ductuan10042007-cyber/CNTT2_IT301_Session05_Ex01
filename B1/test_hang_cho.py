
from hang_cho import RideQueue


def test_empty_queue():
    q = RideQueue()

    assert q.serve() is None
    assert q.size() == 0


def test_cancel_missing_code():
    q = RideQueue()
    q.join("YC01")

    assert q.cancel("YC09") is False
    assert q.size() == 1


def test_position_first_code():
    q = RideQueue()
    q.join("YC01")
    q.join("YC02")

    assert q.position("YC01") == 1


def test_position_last_code():
    q = RideQueue()
    q.join("YC01")
    q.join("YC02")
    q.join("YC03")

    assert q.position("YC03") == 3
