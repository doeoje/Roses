import collection
import generation


treatments = collection.get_treatments()

generation.plot_dense_samples(treatments)
generation.GHZ_burst(treatments)
generation.repetition_rate(treatments)
generation.polarization(treatments)
generation.mirrorVsLens(treatments)
generation.wavelength(treatments)