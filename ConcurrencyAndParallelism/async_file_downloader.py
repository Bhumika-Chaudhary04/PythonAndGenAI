import asyncio


async def download_dataset(dataset_name):
    """Simulate downloading one dataset asynchronously."""
    print(f"Downloading {dataset_name}...")
    await asyncio.sleep(1)
    return dataset_name


async def download_all_datasets(dataset_names):
    """Download multiple datasets concurrently."""
    await asyncio.gather(
        *(download_dataset(dataset_name) for dataset_name in dataset_names)
    )
    print("All downloads complete.")


if __name__ == "__main__":
    datasets = ["dataset1", "dataset2", "dataset3"]

    asyncio.run(download_all_datasets(datasets))
