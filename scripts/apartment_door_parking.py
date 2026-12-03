"""B/C fit-out door parking: openings stay fixed, hinge axes face real walls."""
from math import pi
PARKING={
 'b':{
  'entry':dict(hingeSide='right',angle=-pi,pivotNormal=-.12,parkingWall='b-wall-00',parkingFace='outside'),
  'kitchen':dict(hingeSide='left',angle=-pi,pivotNormal=.09,parkingWall='b-wall-13',parkingFace='hall'),
  'bath':dict(hingeSide='right',angle=-pi/2,parkingAxis=3.415,parkingWall='b-wall-17'),
  'study':dict(hingeSide='left',angle=pi/2,parkingAxis=3.785,parkingWall='b-wall-17'),
  'storage':dict(hingeSide='left',angle=pi/2,parkingAxis=5.635,parkingWall='b-wall-05'),
  'second':dict(hingeSide='right',angle=pi/2,parkingAxis=4.515,parkingWall='b-wall-08'),
  'master':dict(hingeSide='left',angle=-pi/2,parkingAxis=4.885,parkingWall='b-wall-08'),
 },
 'c':{
  'entry':dict(hingeSide='left',angle=pi,pivotNormal=-.12,parkingWall='c-wall-01',parkingFace='outside'),
  'kitchen':dict(hingeSide='right',angle=-pi,pivotNormal=-.09,parkingWall='c-wall-08',parkingFace='hall',allowSliding=True,defaultType='sliding',outside=-1,stack='right'),
  'bath':dict(hingeSide='right',angle=pi/2,parkingAxis=6.815,parkingWall='c-wall-11'),
  'master':dict(hingeSide='right',angle=pi/2,parkingAxis=3.065,parkingWall='c-wall-12'),
  'second':dict(hingeSide='right',angle=pi/2,parkingAxis=5.965,parkingWall='c-wall-02'),
 }
}
def apply(family,doors):
    for door in doors:door.update(PARKING[family][door['id']])
    return doors
