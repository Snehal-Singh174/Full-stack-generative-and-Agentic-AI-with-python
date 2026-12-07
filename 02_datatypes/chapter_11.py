import arrow

brewing_time  = arrow.utcnow()
print(brewing_time)
print(brewing_time.to("Europe/Rome"))

# Output
# 2026-12-01T12:38:59.275235+00:00
# 2026-12-01T13:38:59.275235+01:00

from collections import namedtuple

chaiProfile = namedtuple("chaiProfile", ["flavour", "aroma"])
