from app.formats.image_headers import pgm_p2_header


class PGMWriter:

    def __init__(self, pixel_matrix, img_size):
        self.matrix = pixel_matrix
        self.img_width, self.img_height = img_size


    def write_pgm_p2(self):
        #reconstruction PGM image
        raster = []
        file_name = 'baboonnn.pgm'
        headers = pgm_p2_header(file_name,
                                'Created by rexcompex',
                                self.img_width,
                                self.img_height 
                                ) 

        # pgm headers 
        #headers = f'P2\n# {new_file_name} {new_file_data}\n{self.img_width} {self.img_height}\n255'
        # boas praticas de 70 caracteres por linha ainda nao aplicado
        line_limit = 70
        char = 0
        for line in self.matrix:
            for pixel in line:
                pixel_char_size = (len(str(pixel))+1) # size of pixel plus space
                if (pixel_char_size + char) <= line_limit:
                    raster.append(f'{pixel} ')
                    char += pixel_char_size # count all chars by pixel
                else:
                    char = 0 # reset chars 
                    raster.append('\n') # create new line 
                    raster.append(f'{pixel} ') # append new pixel with space
                    char += pixel_char_size # count all chars by pixel
                    
        joined_raster = ''.join(raster)
        raw_file = f'{headers}\n{joined_raster}'
        with open(f'./{file_name}', 'w') as new_img:
            new_img.write(raw_file)
            return 'img saved'
        