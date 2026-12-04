# v0.4.0
# { "Depends": "py-genlayer:kzybg95x1gn21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz0" }
# In actual genlayer network `:latest` is not allowed and hash must be specified
import genlayer as gl
from genlayer.types import *


class Storage(gl.contract.Contract):
    storage_str: str
    storage_int: u256

    def __init__(self, initial_str_storage: str):
        self.storage_str = initial_str_storage

    @gl.public.view
    def get_storage(self) -> str:
        return self.storage_str

    @gl.public.view
    def debug(self, x: int, *, flag: bool) -> None:
        print(f"debug: {self.storage_int}, {x}, {flag}")

    @gl.public.write
    def update_storage(self, new_storage: str) -> None:
        self.storage_str = new_storage
