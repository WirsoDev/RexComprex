class RLECompressor:
    def __init__(self, matrix, img_data, img_size):
        self.matrix = matrix
        self.img_data = img_data
        self.img_size = img_size
        self.file_type = '.rex'

    def pgm_rle_compressor(self):
        # get img 2d matrix and commpress to RLE 

        runs = [] # save sequences of runs with occurrences

        for line in self.matrix:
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
    

    def save_compressed(self, name, path):
        # save compressed file
        pass