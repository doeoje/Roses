import collection
import generation


treatments = collection.get_treatments()

generation.plot_dense_samples(treatments)
generation.GHZ_burst(treatments)
