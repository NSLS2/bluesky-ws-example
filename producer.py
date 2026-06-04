from bluesky import RunEngine
from bluesky.plans import grid_scan
from bluesky.callbacks.tiled_writer import TiledWriter
from ophyd.sim import det, motor1, motor2
from tiled.client import from_uri
import pyarrow

client = from_uri('http://localhost:8000', api_key='secret')
tw = TiledWriter(client, batch_size=1)
RE = RunEngine()
RE.subscribe(tw)

# img.exposure_time = 3
motor1.delay = 3
motor2.delay = 3
RE(grid_scan([det], motor1, -1, 1, 3, motor2, -1, 1, 3))
