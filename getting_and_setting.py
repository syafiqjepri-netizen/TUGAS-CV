from __future__ import print_function
import os # untuk operasi sistem (membuat path file).
import cv2 # untuk membaca, menampilkan, dan memproses gambar.

#ap = argparse.ArgumentParser() # membuat parser argumen.
#ap.add_argument("-i", "--image", required = True, # mendefinisikan argumen wajib --image.
# help = "Path to the image") # membaca argumen itu dan menyimpannya dalam dictionary args.
#args = vars(ap.parse_args())

pathimg = os.path.join(".", "image.jpg") # Membuat path file gambar bernama image.jpg yang ada di folder yang sama dengan script ("." = current directory).
image = cv2.imread(pathimg) # Membaca gambar dari path pathimg.
cv2.imshow("Original", image) # Menampilkan gambar di jendela dengan nama “Original”.
cv2.waitKey(0) # Menunggu pengguna menekan sembarang tombol sebelum menutup jendela gambar.

#(b, g, r) = image[0, 0]
#print("Pixel at (0, 0) - Red: {}, Green: {}, Blue: {}".format(r,g, b))
#image[0, 0] = (0, 0, 255)
#(b, g, r) = image[0, 0]
#print("Pixel at (0, 0) - Red: {}, Green: {}, Blue: {}".format(r,g, b))

#corner = image[0:100, 0:100]
#cv2.imshow("Corner", corner)
#image[0:100, 0:100] = (0, 255, 0)
#cv2.imshow("Updated", image) # Menampilkan gambar di jendela dengan nama “Original”.
#cv2.waitKey(0) # 