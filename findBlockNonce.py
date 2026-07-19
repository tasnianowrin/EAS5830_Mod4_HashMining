#!/bin/python
import hashlib
import os
import random


def mine_block(k, prev_hash, transactions):
    """
        k - Number of trailing zeros in the binary representation (integer)
        prev_hash - the hash of the previous block (bytes)
        transactions - a set of "transactions" (list of strings)

        Find a nonce such that
        sha256(prev_hash + transactions + nonce)
        has k trailing zero bits.
    """
    if not isinstance(k, int) or k < 0:
        print("mine_block expects positive integer")
        return b'\x00'

    # Build the block contents once
    block = prev_hash

    for tx in transactions:
        block += tx.encode("utf-8")

    nonce_int = 0

    while True:
        nonce = str(nonce_int).encode("utf-8")

        block_hash = hashlib.sha256(block + nonce).digest()

        hash_value = int.from_bytes(block_hash, byteorder="big")

        # Check whether the lowest k bits are all zero
        if (hash_value & ((1 << k) - 1)) == 0:
            break

        nonce_int += 1

    assert isinstance(nonce, bytes), 'nonce should be of type bytes'
    return nonce


def get_random_lines(filename, quantity):
    """
    This is a helper function to get the quantity of lines ("transactions")
    as a list from the filename given.
    Do not modify this function
    """
    lines = []
    with open(filename, 'r') as f:
        for line in f:
            lines.append(line.strip())

    random_lines = []
    for x in range(quantity):
        random_lines.append(lines[random.randint(0, quantity - 1)])
    return random_lines


if __name__ == '__main__':
    filename = "bitcoin_text.txt"
    num_lines = 10
    diff = 20

    transactions = get_random_lines(filename, num_lines)

    # Example previous hash for local testing
    prev_hash = hashlib.sha256(b"genesis").digest()

    nonce = mine_block(diff, prev_hash, transactions)
    print(nonce)