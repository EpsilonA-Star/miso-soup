import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
	try:

		working_dir_abs = os.path.abspath(working_directory)
		target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
		valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

		print (f"result for '{directory}':")

		if not valid_target_dir:
			raise Exception (f'Cannot list "{directory}" as it is outside the permitted working directory')

		if not os.path.isdir(target_dir):
			raise Exception (f'"{directory}" is not a directory')


		dirlist = os.listdir(target_dir)

		for dir in dirlist:
			name = dir
			size = os.path.getsize(os.path.join(target_dir, dir))
			is_folder = os.path.isdir(os.path.join(target_dir, dir))
			print (f"{name}: file_size={size}, is_dir={is_folder}")


		return f'Success: "{directory}" is within the working directory'

	except Exception as e:
		return str(f'Error: {e}')
