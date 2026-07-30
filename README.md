# BlogPlatform

A simple, light weight blog web application built with Flask. This project was created as part of my Task 7 Question 5 of the Techieversity Backend Program learning exercise to understand backend development, routing and templating in Flask

## About the Project
BlogPlatform is a light weight blog application that allows users to view blog posts, filter them by category, search for specific content, and read the full category article. The project focuses on backend logic with minimum frontend styling

This project demonstrates the basics Flask such as routing, jinja2 templating, static file handling & error handling

## Features
- Home page with a welcome message and banner image
- Blog listing page that displays all posts with summaries
- Category filtering to view posts by topic
- Individual post pages with full content
- Search functionality to find posts by title or content
- Custom 404 error page for invalid routes
- Clean black and white styling
- Organiz using Flask blue prints 

## Technologies Used
- Python 3
- Flask
- Jinja2
- HTML5 & CSS
- Git

## How to Run the Project
1. Clone the repository:
`git clone https://github.com/TIZIHMARKP/flask-blog-platform.git`
2. Create a virtual environment
3. Activate the virtual environment
4. Install Flask:
`pip install flask`
5. Run the application
6. Open your browser and go to `http://127.0.0.1:8082`

## Folder Structure Overview
The project is organise into several folders to keep the code clean and understandable

**templates/**  
This folder contains all the HTML files used for rendering all the pages. The `base.html` file is the main layout template which other pages extend. Other templates which are present include the home page, blog listing, category view, post detail, search page, and a custom 404 error page for handling errors

**static/** 
This folder holds all the static assets. Inside `static/css/` you will find the main stylesheet which provides the styling present in the application. The `static/images/` folder contains the banner image displayed on the home page

**routes/**  
This folder contains the blue print files that handle different parts of the application. The main routes handle the home page,  the blog routes handle listing posts, filtering by category, and displaying individual posts, while the search routes manage the search functionality

**data/**  
This folder stores the posts data in a Python list with each post having an id, title, category, summary, content, and date. This acts as a simple database which has been used for the purpose of this project

## Screenshots

Here are some screenshots of the application in Development:

![Home Page Dev](screenshots/1-homePageDev.png)

![Blog Listing Page](screenshots/2-blogPage.png)

![Category Filter Page](screenshots/3-categoryPage.png)

![Post Details Page](screenshots/4-postDetails.png)

![Search Page](screenshots/5-searchPage.png)

![Completed Project](screenshots/6-finalLogic.png)


## Git Branching Strategy

This project was built using a feature/branch workflow. Each feature was developed in its own branch and later merged into the develop and main branch. The branches used include:

- `feature/base-template` - project init and base layout, home page styling
- `feature/blogDisplay` - blog Display with post cards
- `feature/categoryFilter` - category based filtering
- `feature/postDetails` - individual post pages
- `feature/search` - search functionality
- `Develop` - Each of the above branches merge into the develop branch
- `main` - Main branch which contains final work done 

## What I Learned

Building this project helped to increase my understanding of Flask routing, Jinja2 templating, blueprint organization, and handling dynamic content. I also practiced using Git branches.

## Future Improvements

There are several ways I plan to extend this project in the future

- Adding a database like SQLite or PostgreSQL to store posts
- Implement user authentication for creating and editing posts
- Add comments or likes on individual posts
- Create an admin dashboard for managing content
- Deploy the application to a platform like Render


## Acknowledgments
This project was completed as part of a learning assignment to practice Flask backend development

## License
This project is open source and available for anyone to use or modify
This project is open for contribution from anyone

---
Tizih Mark-PrinceWill || Tizih Mark-Prince || Mark-Prince || Tizih Mark Marko || PrinceWill
`Last Update: 30/07/2026`

