from PIL import Image, ExifTags

class Rexcomprex:

    def __init__(self, image):
        self.image = Image.open(image)
    

    def get_img_size(self):
        img = self.image
        img_width, img_height = img.size
        return [img_width, img_height]
    

    def get_img_metadata(self):

        exif_data = self.image.getexif()
        parsed_exif_data = {}
        for key, value in exif_data.items():
            if key in ExifTags.TAGS:
                parsed_exif_data[ExifTags.TAGS[key]] = value
            else:
                parsed_exif_data[key] = value
        img_data = {
            'img_name':self.image.filename,
            'mimetype':self.image.get_format_mimetype(),
            'format':self.image.format,
            'metadata':parsed_exif_data,
        }
        return img_data


    def get_img_matriz(self):
        #return img 2d matriz -> line by line
        img = self.image
        img_width, img_height = self.get_img_size()

        pixel_matrix_2d = []
        px_y = 0
        while px_y < img_height:
            px_row = []
            for px_x in range(img_width):
                px_row.append(img.getpixel([px_x, px_y]))
            pixel_matrix_2d.append(px_row)
            px_y += 1

        return pixel_matrix_2d
    

    def pgm_reconstruction(self):
        #reconstruction PGM image

        img_width, img_height = self.get_img_size()
        img_matrix = self.get_img_matriz()
        raster = []

        new_file_name = 'TESTE.pgm'
        new_file_data = 'created by rexcompex'

        # pgm headers 
        headers = f'P2\n# {new_file_name} {new_file_data}\n{img_width} {img_height}\n255'

        # boas praticas de 70 caracteres por linha ainda nao aplicado
        line_limit = 70
        char = 0
        for line in img_matrix:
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
        with open(f'./{new_file_name}', 'w') as new_img:
            new_img.write(raw_file)
            return 'img saved'
        
    
    def pgm_rle_compressor(self):
        # get img 2d matrix and commpress to RLE 

        img_matrix = self.get_img_matriz()
        runs = [] # save sequences of runs with occurrences

        for line in img_matrix:
            #last_pixel_value = '' # check to break the run
            run = []
            group = [line[0], 1]
            
            for pixel in line[1:]:
                if pixel == group[0]:
                    group = [pixel, group[1] + 1]
                else:
                    run.append(group)
                    group = [pixel, 1]
                #last_pixel_value = pixel
            run.append(group)
            runs.append(run)
        return runs




        



