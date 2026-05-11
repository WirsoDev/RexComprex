from PIL import Image, ExifTags

class ImageParser:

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


    def get_img_matrix(self):
        #return img 2d matrix -> line by line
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
         




        



