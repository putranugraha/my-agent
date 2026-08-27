from iris_assistant.commands import parse_command, parse_music_reply
from iris_assistant.dataset import load_personal_examples


def test_personal_examples_remain_supported() -> None:
    examples = load_personal_examples()
    assert examples, "Dataset personal tidak boleh kosong"

    for example in examples:
        command = parse_command(example.text)
        if command.action.value == "unknown" and example.source == "follow_up":
            command = parse_music_reply(example.text)

        assert command.action.value == example.action, example.text
        assert command.query == example.query, example.text

