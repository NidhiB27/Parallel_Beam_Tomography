import numpy as np
import scipy.ndimage as nd
import matplotlib.pyplot as plt

plt.rcParams["image.cmap"] = "gray"
plt.rcParams["image.interpolation"] = "none"

def simulate_acquisition(sample, angles):
    """
    Simulate data aquisition in tomography from line projections.
    Forwardproject a given input sample slice to obtain a simulated sinogram.
    """
    sh = np.shape(sample)                # calculate shape of sample
    Nproj = len(angles)                  # calculate number of projections

    # define empty sinogram container, angles along y-axis
    sinogram = np.zeros((Nproj, sh[1]))

    # loop over all projections
    for proj in np.arange(Nproj):
        print("Simulating:     %03i/%03i" % (proj+1, Nproj), end="\r", flush=True)

        im_rot = nd.rotate(sample, angle=angles[proj], reshape=False) # this just rotates the original image of the sample, equivalent to detector rotating around the sample
        sinogram[proj] = np.sum(im_rot, axis=0)
    return sinogram

def ramp_filter_sinogram(sinogram):
    """
    Filter a given sinogram using a ramp filter
    """

    Nproj, Npix = np.shape(sinogram)

    # Generate basic ramp filter
    ramp_filter = np.abs(np.fft.fftfreq((Npix))) # np.abs is important

    # filter the sinogram in Fourier space in detector pixel direction
    # Use the np.fft.fft along the axis=1
    sino_ft = np.fft.fft(sinogram, axis=1)

    # Multiply the ramp filter onto the 1D-FT of the sinogram and transform it
    # back into spatial domain
    filtered_sino = np.real(np.fft.ifft(sino_ft * ramp_filter, axis=1))

    return filtered_sino

def backprojection(filtered_sino, angles):
    """
    Backproject a given sinogram.
    """

    # define empty container for reconstruction of sample
    Nproj, Npix = np.shape(filtered_sino)
    reconstruction = np.zeros((Npix, Npix))

    # loop over all projections
    for proj in np.arange(Nproj): 
        print("Reconstructing: %03i/%i" % (proj+1, Nproj), end="\r", flush=True)

        backprojection = np.tile(filtered_sino[proj, :], (Npix, 1))
        backprojection /= Npix  # Just normalization
        rotated_backprojection = nd.rotate(backprojection, -angles[proj], reshape=False)

        # Add the rotated backprojection
        reconstruction += rotated_backprojection
    return reconstruction


