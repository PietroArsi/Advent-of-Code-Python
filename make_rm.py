import os
from jinja2 import Template
from datetime import datetime

years= [int(x) for x in range(2015, datetime.now().year+1)]#[2015, 2016 ,2017, 2018, 2019, 2020, 2021, 2022, 2023]
dirnames = [f"day{day:02}" for day in range(1, 26)]

file_check = {}
for year in years:
    file_check[year] = {}
    for day in range(1, 26):
        try:
            file_check[year][day] = (1 if len(os.listdir(path = f"{year}/day{day:02}")) > 0 else 0)
        except:
            file_check[year][day] = 0

with open("templates/readme.html", "r") as f:
    t = Template(f.read())

rendered_template = t.render(years = file_check.keys(), file_check=file_check, dirnames=dirnames)

with open("README.md", "w+") as f:
    f.write(rendered_template)