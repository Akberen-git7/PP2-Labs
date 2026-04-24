import shutil


shutil.copy("example.txt", "test_dir/example.txt")


shutil.move("test_dir/example.txt", "example_moved.txt")