"""Offline Cartesian pick-and-place sequencer (no live robot commands)."""
from dataclasses import dataclass
import json

@dataclass(frozen=True)
class Step:
    action: str
    xyz: tuple[float,float,float]
    grasp: bool

def sequence(pick,place,clearance=.10):
    if len(pick)!=3 or len(place)!=3 or clearance<=0: raise ValueError("Invalid Cartesian pose or clearance")
    z=max(pick[2],place[2])+clearance
    up_pick=(*pick[:2],z);up_place=(*place[:2],z)
    return [Step("approach",up_pick,False),Step("descend",tuple(pick),False),
            Step("grasp",tuple(pick),True),Step("lift",up_pick,True),
            Step("transfer",up_place,True),Step("lower",tuple(place),True),
            Step("release",tuple(place),False),Step("retreat",up_place,False)]
if __name__=="__main__":
    print(json.dumps([s.__dict__ for s in sequence((.3,.1,.05),(.4,-.1,.05))],indent=2))
