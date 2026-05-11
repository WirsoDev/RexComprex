

def pgm_p2_header(filename, file_data, img_width, img_height):
    headers = f'P2\n# {filename} {file_data}\n{img_width} {img_height}\n255'
    return headers


    