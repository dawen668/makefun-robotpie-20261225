import os

LINE = "I ate the last mince pie at 6 a.m. to protect Christmas: one pie, no witnesses, and my crumb tray has already pled the Fifth."

def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')

if __name__ == '__main__':
    main()
