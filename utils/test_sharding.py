
import argparse

import pytest


class TestShardPlugin:

    def __init__(self, shard_index, total_shards):

        self.shard_index = shard_index
        self.total_shards = total_shards

    @pytest.hookimpl(trylast=True)
    def pytest_collection_modifyitems(self, config, items):

        all_items = sorted(
            items,
            key=lambda item: item.nodeid
        )

        selected_items = all_items[
            self.shard_index::self.total_shards
        ]

        selected_ids = {
            item.nodeid for item in selected_items
        }

        deselected_items = [
            item for item in all_items
            if item.nodeid not in selected_ids
        ]

        items[:] = selected_items

        config.hook.pytest_deselected(
            items=deselected_items
        )

        print(
            f"\nShard {self.shard_index + 1}/"
            f"{self.total_shards}: "
            f"{len(selected_items)} of "
            f"{len(all_items)} tests selected"
        )

        for item in selected_items:

            print(f"  {item.nodeid}")


def main():

    parser = argparse.ArgumentParser(
        description="Run a shard of the Pytest test suite"
    )

    parser.add_argument(
        "--shard-index",
        type=int,
        required=True
    )

    parser.add_argument(
        "--total-shards",
        type=int,
        required=True
    )

    args, pytest_args = parser.parse_known_args()

    if args.total_shards < 1:

        parser.error(
            "Total shards must be at least 1"
        )

    if not 0 <= args.shard_index < args.total_shards:

        parser.error(
            "Shard index must be between 0 "
            "and total shards minus 1"
        )

    plugin = TestShardPlugin(
        shard_index=args.shard_index,
        total_shards=args.total_shards
    )

    exit_code = pytest.main(
        pytest_args,
        plugins=[plugin]
    )

    raise SystemExit(exit_code)


if __name__ == "__main__":

    main()