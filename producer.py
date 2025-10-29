from bluesky import RunEngine
from bluesky.plans import scan
from bluesky.callbacks.tiled_writer import TiledWriter
from ophyd.sim import det, motor, img
from tiled.client import from_uri

client = from_uri('http://localhost:8000', api_key='secret')
tw = TiledWriter(client, batch_size=1)
RE = RunEngine()
RE.subscribe(tw)

# img.exposure_time = 3
motor.delay = 3
RE(scan([det, img], motor, -1, 1, 3))
