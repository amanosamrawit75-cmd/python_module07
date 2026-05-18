from abc import ABC, abstractmethod


class HealCapability(ABC):
    """Abstract mixin for Creatures that can heal."""

    @abstractmethod
    def heal(self) -> str:
        pass


class TransformCapability(ABC):
    """Abstract mixin for Creatures that can transform."""

    def __init__(self) -> None:
        self.transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass
