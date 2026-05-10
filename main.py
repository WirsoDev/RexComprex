from app import Rexcomprex

pgm_imgs = [
    './IMGS/PGM/apollonian_gasket.ascii.pgm',
    './IMGS/PGM/baboon.ascii.pgm',
    './IMGS/PGM/balloons.ascii.pgm',
    './IMGS/PGM/brain_398.ascii.pgm',
]

PPM_imgs = [
    './IMGS/PPM/sample_640×426.ppm'
]

compress = Rexcomprex(pgm_imgs[1])

if __name__ == '__main__':
    #get file type
    file_type = compress.get_img_metadata()
    x = compress.pgm_rle_compressor()

    print(x)