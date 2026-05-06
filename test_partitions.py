from sympy.utilities.iterables import partitions

def test_partitions():
    # Test that each partition is a unique dictionary object
    parts = list(partitions(6, k=2))
    assert len(parts) == len(set(id(p) for p in parts)), "Partitions are not unique objects"

    # Test that modifying one partition doesn't affect others
    parts[0][1] = 100
    assert all(p.get(1, 0) != 100 for p in parts[1:]), "Modifying one partition affected others"

    print("All tests passed successfully.")

if __name__ == "__main__":
    test_partitions()
