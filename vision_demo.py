"""Synthetic image-to-workspace coordinate example, independent of course lab assets."""
import numpy as np
from waypoints import sequence

def pixel_to_world(pixel, image_points, world_points):
    pixels=np.asarray(image_points,dtype=float)
    design=np.column_stack([pixels,np.ones(len(pixels))])
    transform,_,rank,_=np.linalg.lstsq(design,np.asarray(world_points),rcond=None)
    if rank<3:raise ValueError("Need noncollinear calibration points")
    return np.r_[pixel,1.] @ transform

def detect_centroid(image,color):
    mask=np.all(image==np.asarray(color,dtype=np.uint8),axis=-1)
    rows,cols=np.nonzero(mask)
    if len(rows)==0:raise ValueError("No matching pixels")
    return np.array([cols.mean(),rows.mean()])

def demo():
    image=np.zeros((120,160,3),dtype=np.uint8)
    image[42:62,80:100]=[0,255,0] # RGB, synthetic
    center=detect_centroid(image,[0,255,0])
    xy=pixel_to_world(center,[[0,0],[159,0],[0,119]],[[.1,.1],[.5,.1],[.1,-.2]])
    pick=(*xy,.05)
    return image,center,sequence(pick,(.4,-.1,.05))
if __name__=="__main__":
    import json
    _,_,steps=demo()
    print(json.dumps([s.__dict__ for s in steps],indent=2))
