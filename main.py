from app import ImageParser
from app import RLECompressor
from app import PGMWriter
from app.data import PGM_IMGS, PPM_IMGS


parser = ImageParser(PGM_IMGS[3])
matrix = parser.get_img_matrix()
img_data = parser.get_img_metadata()
img_size = parser.get_img_size()

rle_compressor = RLECompressor(matrix, img_data, img_size)
pgm_compress = rle_compressor.save_compressed(path='./IMGS/PGM/', name="brain_398.ascii")

#writer = PGMWriter(matrix, img_size)
#write_pgm = writer.write_pgm_p2()

if __name__ == '__main__':
    print(pgm_compress)
