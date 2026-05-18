from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0.factory import CreatureFactory
from ex1.capability import HealCapability, TransformCapability


def test_healing_factory(factory: CreatureFactory) -> None:
    """Test a healing creature factory."""
    for label in ("base", "evolved"):
        print(f" {label}:")
        if label == "base":
            creature = factory.create_base()
        else:
            creature = factory.create_evolved()
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())


def test_transform_factory(factory: CreatureFactory) -> None:
    """Test a transform creature factory."""
    for label in ("base", "evolved"):
        print(f" {label}:")
        if label == "base":
            creature = factory.create_base()
        else:
            creature = factory.create_evolved()
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


if __name__ == "__main__":
    print("Testing Creature with healing capability")
    healing_factory = HealingCreatureFactory()
    test_healing_factory(healing_factory)

    print()
    print("Testing Creature with transform capability")
    transform_factory = TransformCreatureFactory()
    test_transform_factory(transform_factory)
