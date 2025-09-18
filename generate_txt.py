from pathlib import Path

def generate_txt_files_simple(dataset_root):
    """
    为标准数据集结构生成train/val/test的TXT文件
    只包含图片路径，每行一个路径
    """
    dataset_path = Path(dataset_root).resolve()  # 获取绝对路径
    
    print("开始生成TXT文件...")
    print(f"数据集目录: {dataset_path}")
    
    # 为每个分割集生成TXT文件
    for split in ['train', 'val', 'test']:
        images_dir = dataset_path / split / 'images'
        
        # 检查图像目录是否存在
        if not images_dir.exists():
            print(f"跳过 {split}: 目录不存在 - {images_dir}")
            continue
        
        # 获取所有图片文件（支持多种格式）
        image_files = []
        for ext in ['*.jpg', '*.jpeg', '*.png', '*.bmp']:
            image_files.extend(sorted(images_dir.glob(ext)))
        
        if not image_files:
            print(f"跳过 {split}: 没有找到图片文件")
            continue
        
        # 生成TXT文件
        output_file = dataset_path / f"{split}.txt"
        
        # 写入TXT文件（使用绝对路径）
        with open(output_file, 'w', encoding='utf-8') as f:
            for img_path in image_files:
                # 生成绝对路径
                abs_path = str(img_path.resolve())
                f.write(abs_path + '\n')
        
        print(f"✓ 生成 {split}.txt: {len(image_files)} 张图片")
    
    print("\n✅ 完成！TXT文件已生成")

def check_existing_files(dataset_root):
    """检查已生成的TXT文件"""
    dataset_path = Path(dataset_root)
    
    print("检查已存在的TXT文件...")
    for split in ['train', 'val', 'test']:
        txt_file = dataset_path / f"{split}.txt"
        if txt_file.exists():
            with open(txt_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            print(f"✓ {split}.txt: {len(lines)} 个路径")
            if lines:
                print(f"  示例: {lines[0].strip()}")
        else:
            print(f"- {split}.txt: 不存在")

if __name__ == "__main__":
    # 设置您的数据集路径
    dataset_path = "/home/maoluois/mindspore/mindyolo/FishData"
    
    # 生成TXT文件
    generate_txt_files_simple(dataset_path)
    
    # 检查生成的文件
    print("\n" + "="*50)
    check_existing_files(dataset_path)