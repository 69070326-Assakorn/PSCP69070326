"""CLASSIFY"""
DICT = {}
while True:
    s = input()
    if s == "END":
        break
    year = int(s[:2])
    faculty = int(s[2:4])
    if year not in DICT:
        DICT[year] = {}
    if faculty not in DICT[year]:
        DICT[year][faculty] = 0
    DICT[year][faculty] += 1

prev_year = None

for year in sorted(DICT):
    for faculty in sorted(DICT[year]):
        if year == prev_year:
            print("--", faculty, DICT[year][faculty])
        else:
            print(year, faculty, DICT[year][faculty])
        prev_year = year
