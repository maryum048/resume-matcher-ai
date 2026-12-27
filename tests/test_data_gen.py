from matcher.data_gen import generate_dataset


def test_same_seed_same_data():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)
    assert run1 == run2


def test_counts():
    data = generate_dataset(seed=42)
    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["applications"]) == 1200