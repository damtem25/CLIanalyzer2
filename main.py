import json

PACKAGE_PATH = "package.json"

def main():
    with open(PACKAGE_PATH, 'r') as file :
        data = json.load(file)

    if data['mode'] not in ['test', 'real']:
        print("mode должен быть или test или real")
        exit(0)
    

    for key, arg in data.items():
        print(key, arg, sep=': ')

if __name__ == "__main__":
    main()