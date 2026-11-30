"""Record the numerical interval runtime used by fresh arithmetic checks."""
import flint
from flint import arb, acb, ctx

ctx.prec = 128
print('python-flint', flint.__version__)
print('precision', ctx.prec)
print('pi', arb.pi())
print('sqrt2 encloses its square:', (arb(2).sqrt() ** 2).contains(2))
print('complex exponential of zero:', acb(0).exp())
