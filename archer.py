    import random

    from personnage import Personnage


    class Archer(Personnage):
        """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

        def __init__(self, nom: str, pv: int, dexterite: float, fleches: int) -> None:
            super().__init__(nom, pv)  
            self._fleches=fleches
            self._dexterite=dexterite
        def get_fleches(self) -> int:
            return self._fleches

        def attaquer(self) -> int:
            if self._fleches<=0:
                self._fleches=0
                return 2
            else:
                self._fleches-=1
                if random.random()<self._dexterite:
                    return 10
                else:
                    return 0

        def __str__(self) -> str:
            return f"{self._nom} ({self._pv}/{self._pv_max}) [{self._fleches} fleches]"

