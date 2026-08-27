from iris_assistant.dataset import iter_massive_play_music, load_personal_examples


def test_personal_dataset_schema() -> None:
    examples = load_personal_examples()
    assert all(example.text.strip() for example in examples)
    assert all(example.action.strip() for example in examples)


def test_processed_massive_contains_both_locales() -> None:
    rows = list(iter_massive_play_music())
    assert len(rows) == 1_876
    assert {row["locale"] for row in rows} == {"id-ID", "en-US"}
    assert {row["intent"] for row in rows} == {"play_music"}
