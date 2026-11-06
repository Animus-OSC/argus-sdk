"""Public contract data; no implicit network calls or execution authority."""
from .contracts import contract_names, load_schema

__all__ = ["contract_names", "load_schema"]
__version__ = "0.1.0"
