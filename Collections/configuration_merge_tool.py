def merge_configurations(*configs):
    merged_config = {}

    for config in configs:
        merged_config.update(config)

    return merged_config


if __name__ == "__main__":
    print(merge_configurations({"timeout": 10}, {"timeout": 20, "debug": True}))
