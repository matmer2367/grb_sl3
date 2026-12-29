'''Own firms: player-founded firms that farm one score type. They eat an input score type, and as long as it is fed they
maintain themselves and grow; in the background they produce their output score type (credited with the next report).'''

# output score -> (name, input score, hunger multiplier, cost multiplier)
# Every firm lives on BR (Brutality: your brutal kills are the muscle that keeps the works running). TCH is very valuable: its works eat much more and cost more.
KINDS = {
    "CL":   ("CL FARM",   "BR", 1.0, 1.0),
    "CNTR": ("CNTR HUB",  "BR", 1.5, 1.3),
    "MED":  ("MED CLINIC","BR", 3.5, 2.2),
    "TCH":  ("TCH WORKS", "BR", 3.0, 2.0),
}
KIND_ORDER = ["CL", "CNTR", "TCH", "MED"]

CONTROL_GROW = 0.25     # taken-over firm: growth value per BR fed
FOUND_FEE = 300          # BR, paid once (domestic)
FOUND_CAPITAL = 200      # BR, start capital of the firm (buffer, refunded on shut down)
OFFSHORE_FEE_MULT = 2.5
OFFSHORE_CAPITAL_MULT = 2.0
OFFSHORE_PROD_MULT = 1.2

START_SIZE = 20.0
MIN_SIZE = 20.0
MAX_SIZE = 200.0
OFFSHORE_MAX_SIZE = 300.0
FEED_RATE = 0.5          # input needed per report per size point
PROD_RATE = 0.55         # output per report per size point (fully fed)
GROW = 0.05              # growth per fully fed report
DECAY = 0.06             # shrink per report x missing coverage
EXTERNAL_SHARE = 0.25    # share of the need that one fitting good firm feeds
FEEDER_GROW = 0.10      # growth value a feeding good firm gets per BR it feeds (more demand, more trade)
POOL_MAX_REPORTS = 8     # the input pool holds at most this many reports of need
FEED_STEP = 20           # input points per key press

OWN_SHARE = 80          # player holds at least 80% of every own firm; output scales with this share
