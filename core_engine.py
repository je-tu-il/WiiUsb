# -*- coding: utf-8 -*-
"""Wii & GameCube WBFS Disk Management Engine"""
def parse_wbfs_header(magic_bytes):
    # 'WBFS' magic: 0x57424653
    is_wbfs = magic_bytes[:4] == b"WBFS"
    return {
        "is_valid_wbfs": is_wbfs,
        "magic": magic_bytes[:4].decode("ascii", errors="ignore"),
        "filesystem": "WBFS (Wii Backup File System)" if is_wbfs else "FAT32/NTFS"
    }
