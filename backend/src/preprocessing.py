"""
Legacy compatibility module: re-exports from src.preprocessing package.
"""
from src.preprocessing.engine import PreprocessingEngine
from src.preprocessing.gan import SonarGANEnhancer

__all__ = ["PreprocessingEngine", "SonarGANEnhancer"]