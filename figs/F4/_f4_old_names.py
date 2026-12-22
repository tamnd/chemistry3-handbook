"""Ten old names for the figures of F4, Chapter 1. Each was read on the page of the Méthode of 1787 that is given here, with
the new name of the same line. tells has what a reader of today can take from the old name."""

from _f4_tags import COUNT, MARK, MINUS, PLUS, STRUT, page, tint

# old name, page, new name of 1787, name of today, what the old name tells
TEN = (("sucre de saturne", 139, "acétite de plomb", "lead(II) acetate", ("taste", "metal")),
       ("vitriol de Chypre", 142, "sulfate de cuivre", "copper(II) sulfate", ("look", "place")),
       ("sel d'Epsom", 136, "sulfate de magnésie", "magnesium sulfate", ("place",)),
       ("sel de Glauber", 136, "sulfate de soude", "sodium sulfate", ("person",)),
       ("sel marin", 137, "muriate de soude", "sodium chloride", ("place",)),
       ("safran de mars", 134, "oxide de fer", "iron oxide", ("look", "metal")),
       ("beurre de zinc", 115, "muriate de zinc sublimé", "zinc chloride", ("look", "metal")),
       ("cristaux de lune", 118, "nitrate d'argent", "silver nitrate", ("look", "metal")),
       ("huile de vitriol", 124, "acide sulfurique", "sulfuric acid", ("look",)),
       ("lait de chaux", 125, "chaux délayée dans l'eau", "calcium hydroxide in water", ("look", "metal")))
KINDS = ("taste", "look", "place", "person", "metal")

__all__ = ["COUNT", "KINDS", "MARK", "MINUS", "PLUS", "STRUT", "TEN", "page", "tint"]
