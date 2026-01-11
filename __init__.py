"""
標點 Biaodian - 中文標點符號自動恢復

零依賴、純規則的中文標點恢復工具。

使用方式：
    from biaodian import add_punctuation
    result = add_punctuation("我跟你說啊這個東西真的很厲害")
"""

from .biaodian import (
    add_punctuation,
    add_punctuation_batch,
    add_particle,
    add_sentence_starter,
    add_question_word,
    add_protected_word,
    run_tests,
    __version__,
)

__all__ = [
    'add_punctuation',
    'add_punctuation_batch',
    'add_particle',
    'add_sentence_starter',
    'add_question_word',
    'add_protected_word',
    'run_tests',
    '__version__',
]
