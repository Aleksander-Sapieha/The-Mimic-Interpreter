import sys

class MimicInterpreter:
    def __init__(self, path):
        self.path = path

    def interpret_from_file(self):
        with open(self.path, 'r') as file:
            code = file.read()
        return code

    def main(self):
        try:
            result = self.interpret_from_file(self.path)
            print(result)
        except Exception as e:
            print(f"Error: {e}")


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: ./mimic.exe <filename>")
        sys.exit(1)
    filepath = sys.argv[1]
    mimic = MimicInterpreter(filepath)
