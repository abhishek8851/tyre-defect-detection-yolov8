import os
import shutil
import random

# Configuration
input_folder = '/home/abhishek/Downloads/Main_Combine_DataSet/combines'  # folder with all images and .txt files
output_folder = '/home/abhishek/Downloads/Main_Combine_DataSet/split_data'
image_extensions = ('.jpg', '.jpeg', '.png', '.bmp')

# Split ratios
train_ratio = 0.7
val_ratio = 0.2
test_ratio = 0.1

# Create folders
for split in ['train', 'val', 'test']:
    os.makedirs(os.path.join(output_folder, split, 'images'), exist_ok=True)
    os.makedirs(os.path.join(output_folder, split, 'labels'), exist_ok=True)

# Gather all image files that have corresponding .txt files
all_files = os.listdir(input_folder)
image_files = [f for f in all_files if f.lower().endswith(image_extensions)]

# Filter only those with corresponding .txt annotation
paired_files = [f for f in image_files if os.path.exists(os.path.join(input_folder, os.path.splitext(f)[0] + '.txt'))]

# Shuffle for randomness
random.shuffle(paired_files)

# Calculate split sizes
total = len(paired_files)
train_count = int(total * train_ratio)
val_count = int(total * val_ratio)

train_files = paired_files[:train_count]
val_files = paired_files[train_count:train_count + val_count]
test_files = paired_files[train_count + val_count:]

splits = [('train', train_files), ('val', val_files), ('test', test_files)]

# Copy files
for split_name, files in splits:
    for img_file in files:
        base_name = os.path.splitext(img_file)[0]
        txt_file = base_name + '.txt'

        # Source paths
        img_src = os.path.join(input_folder, img_file)
        txt_src = os.path.join(input_folder, txt_file)

        # Destination paths
        img_dst = os.path.join(output_folder, split_name, 'images', img_file)
        txt_dst = os.path.join(output_folder, split_name, 'labels', txt_file)

        shutil.copy2(img_src, img_dst)
        shutil.copy2(txt_src, txt_dst)

    print(f"✅ {split_name} set: {len(files)} samples")

print("🎉 Dataset successfully split into train, val, and test sets.")
