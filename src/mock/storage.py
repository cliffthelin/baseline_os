from typing import List, Dict

def get_mock_disks() -> List[Dict]:
    return [
        {
            "name": "nvme0n1",
            "size": "512GB",
            "model": "Samsung SSD 970 PRO",
            "partitions": [
                {"name": "nvme0n1p1", "size": "512MB", "fs": "vfat", "mountpoint": "/boot/efi"},
                {"name": "nvme0n1p2", "size": "511GB", "fs": "ext4", "mountpoint": "/"},
            ]
        },
        {
            "name": "sda",
            "size": "1TB",
            "model": "WDC WD10EZEX",
            "partitions": [
                {"name": "sda1", "size": "1TB", "fs": "ntfs", "mountpoint": None}
            ]
        }
    ]
