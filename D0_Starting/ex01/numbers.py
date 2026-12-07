def read_numbers():
	with open('numbers.txt', 'r') as numbers_file:
		content = numbers_file.read()

		content = content.replace('\n', '')
		content = content.replace(',', '\n')

		print(content)

if __name__ == '__main__':
    read_numbers()
