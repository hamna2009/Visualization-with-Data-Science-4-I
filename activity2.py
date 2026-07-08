import matplotlib.pyplot as visual
import numpy

numpy.random.seed(2000)
num_points = 1000
num_bins= 20

x = numpy.random.randn(num_points)
y= .8**x + numpy.random.randn(1000) + 17

fig, axs= visual.subplot(1,1, figsize=(10,7), tight_layout=True)
axs.hist(x, bins=num_bins)
visual.show()



