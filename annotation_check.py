import os
import cv2

def create_folders(base_folder, output_folder):

    os.makedirs(output_folder,exist_ok=True)
    base_folder_path = os.path.join(base_folder)
    output_folder_path = os.path.join(output_folder)

    class_labels = set()
    list_imgs=[]
    list_txt = []
    for filename in os.listdir(base_folder_path):
        if filename.endswith((".png", ".jpeg", ".jpg",".bmp")):
            list_imgs.append(filename)
        else:
            list_txt.append(filename)
    print(len(list_imgs))
    print(len(list_txt))
    for ind,fname in enumerate(list_txt):
        if fname.endswith((".txt")):
            # image_extension = os.path.splitext(filename)[1]
            image_extension=list_imgs[ind].split(".")[-1]
            if fname.endswith(".txt"):
                with open(os.path.join(base_folder_path, fname), 'r') as file:
                    lines = file.readlines()

                    for line in lines:
                        print(fname)
                        try:
                            if not line.strip():
                                del_txt_file = os.path.join(base_folder_path, fname)
                                if os.path.exists(del_txt_file):
                                    os.remove(del_txt_file)
                                print(f"Successfully deleted text file: {del_txt_file}")

                                del_img_file = os.path.join(base_folder_path, fname[:-len(image_extension)] + image_extension)
                                if os.path.exists(del_img_file):
                                    os.remove(del_img_file)
                                print(f"Successfully deleted image file: {del_img_file}")
                            else:
                                class_label, x, y, w, h = map(float, line.split())
                                class_labels.add(class_label)
                        except Exception as e:
                            print(e)    
                        

                        # image_extension = os.path.splitext(filename)[1]
                        print(image_extension)
                        image_path = os.path.join(base_folder_path, fname[:-len(image_extension)] + image_extension)
                        print(image_path)
                        # if os.path.exists(image_path):
                        if image_path!="":
                            print("here")
                            img = cv2.imread(image_path)

                            img_h, img_w, _ = img.shape
                            x_pixel = int((x - w / 2) * img_w)
                            y_pixel = int((y - h / 2) * img_h)
                            w_pixel = int(w * img_w)
                            h_pixel = int(h * img_h)

                            x_pixel = max(0, x_pixel)
                            y_pixel = max(0, y_pixel)
                            w_pixel = min(w_pixel, img_w - x_pixel)
                            h_pixel = min(h_pixel, img_h - y_pixel)

                            cropped_img = img[y_pixel:y_pixel + h_pixel, x_pixel:x_pixel + w_pixel]

                            label_folder = os.path.join(output_folder_path, str(int(class_label)))
                            print(label_folder)
                            os.makedirs(label_folder, exist_ok=True)

                            output_image_path = os.path.join(label_folder, fname[:-len(image_extension)] + "_cropped.jpg")
                            cv2.imwrite(output_image_path, cropped_img)

    print(f"Cropped images saved in folders for labels: {', '.join(map(str, class_labels))}")

base_folder = "/home/abhishek/Downloads/Main_Combine_DataSet/combines"
output_folder = "/home/abhishek/Downloads/Main_Combine_DataSet/dataAnnotationsCheck"

create_folders(base_folder, output_folder)