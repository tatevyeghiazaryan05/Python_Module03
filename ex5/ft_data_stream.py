import random
import typing


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players_name = ["bob", "alice", "dylan", "charlie"]
    actions = ["run", "eat", "sleep",
               "grab", "move", "climb",
               "swim", "release"]
    while True:
        player = random.choice(players_name)
        action = random.choice(actions)
        yield (player, action)


def consume_event(events: list[tuple[str, str]]
                  ) -> typing.Generator[tuple[str, str], None, None]:
    while (len(events) > 0):
        element = random.choice(events)
        events.remove(element)
        yield element


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")

    events = gen_event()
    for e in range(1000):
        event = next(events)
        print(f"Event {e}: Player {event[0]} did action {event[1]}")
    event_list = []
    events2 = gen_event()
    for e in range(10):
        event2 = next(events2)
        event_list.append(event2)
    print(f"Built list of 10 events: {event_list}")
    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")
