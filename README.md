## Lyftr AI – Universal Website Scraper (Stage A)

This is a scrapping website where we are handling both static as well as js rendered urls . Everything wheather request body or response recieved will be in json format only . we will be providing some all the information regarding that ursl like its title , description , its url , time at which that scrapping was done everything will be provided in post api.

##  Project Structure
LyftrAI_scrapper/
app
    scraper
        js_scraper.py
        static_scraper.py
templates
    index.html
capabilities.json
design_notes.md
README.md
requirements.txt
run.sh

## How to set up and run the project

-create a venv environment 
-activate that created environment
-install all the tequired dependencies
-finally run that website ipon its completion

all the exact commands have been provided in run.sh

## links used for checking this website

- https://en.wikipedia.org/wiki/Artificial_intelligence — static page
- https://vercel.com/ — JS-heavy marketing page with tabs
- https://news.ycombinator.com/ — pagination to depth 3

## limitation

-Here we have not given so much importance on authentication ,just cheking if the url starts with http(s) or not and giving some timeouts to avoid infinite rendering or processing.
- Login-protected websites are not supported
# LyftrAI_Scrapper
