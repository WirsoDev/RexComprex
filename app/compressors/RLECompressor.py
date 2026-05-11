class RLECompressor:

    def __init__(self, matrix, img_data, img_size):
        self.matrix = matrix
        self.img_data = img_data
        self.img_width, self.img_height = img_size
        self.file_type = '.rex'


    def compress(self):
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
    

    def metadata(self):
        signature = 'REX'
        compression_method = 'rle'
        version = '1.0'
        format = 'pgm p2'
        mode = 'grayscale'
        max_value = '255'
        metadata = f"{signature}\n{compression_method}\n{version}\n{format}\n{mode}\n{self.img_width}\n{self.img_height}\n{max_value}\n"
        return metadata


    def build_compress_file(self):
        compress_runs = self.compress()
        encoded_runs_list = []
        for run in compress_runs:
            encoded_runs_list.append('\n')
            for encoded_runs in run:
                encoded_runs_list.append(f'{encoded_runs[0]}:{encoded_runs[1]} ')
        joined_bit_list = ''.join(encoded_runs_list)
        return f'{self.metadata()}{joined_bit_list}'
    

    def save_compressed(self, name, path):
        compressed_file = self.build_compress_file()
        with open(f'{path}{name}{self.file_type}', 'w') as c_file:
            c_file.write(compressed_file)
            return ' Compressed file saved'