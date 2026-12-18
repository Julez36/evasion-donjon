from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        super().__init__(nom,pv) 
        self._mana: int = mana               # À COMPLÉTER : attributs _mana et _mana_max (le mana de départ est aussi le maximum)
        self._mana_max: int = mana

    def get_mana(self) -> int:
        return self._mana 

    def attaquer(self) -> int:
        if self._mana >= 5:
            self._mana -= 5
            return 12
        else:
            return 2

    def boire_potion(self) -> None:
        self._mana = self._mana_max
        super().boire_potion()

    def __str__(self) -> str:
        # Exemple : "Merlin (30/30 PV) [40 mana]"
        return f"{self._nom} ({self._pv}/{self._pv_max} PV) [{self._mana} mana]"
