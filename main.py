import collection
import generation


treatments, limits_of_detection = collection.get_treatments()
treatments, limits_of_detection = collection.get_set_y(treatments, limits_of_detection)

generation.plot_dense_samples(treatments,limits_of_detection)
generation.GHZ_burst(treatments, limits_of_detection)
generation.repetition_rate(treatments, limits_of_detection)
generation.polarization(treatments, limits_of_detection)
generation.mirrorVsLens(treatments, limits_of_detection)
generation.wavelength(treatments, limits_of_detection)
generation.MHZ_burst(treatments,limits_of_detection)