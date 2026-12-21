# CS 340 Portfolio Reflection
**Ricki Brandon**  
Southern New Hampshire University  
Bachelor of Science in Computer Science

## Project Overview

This project was completed for CS 340 and involved developing a dashboard for Grazioso Salvare. The dashboard connects to a MongoDB database containing animal shelter records and allows users to filter, view, and analyze animal information to help identify potential rescue animals.

The project uses Python, MongoDB, Dash, and Plotly to create an interactive dashboard with filtering options, a data table, a breed chart, and a geographical map.

## 1. Writing Maintainable, Readable, and Adaptable Programs

I write maintainable and adaptable programs by breaking code into smaller sections and giving each section a specific responsibility. One example of this was the CRUD Python module I created for Project One. Instead of putting all of the database operations directly into my dashboard code, I created a separate module to handle creating, reading, updating, and deleting records in MongoDB.

This made the dashboard easier to manage because the database connection and operations were handled separately from the visual components. It also made the code easier to troubleshoot and update. For example, I could change how the database was accessed without having to rewrite the entire dashboard.

Another advantage of using a CRUD module is that it can be reused in future projects. The same general structure could be adapted for inventory systems, customer databases, employee records, or other applications that need to communicate with a database.

## 2. Approaching Problems as a Computer Scientist

When approaching a problem as a computer scientist, I start by identifying what the client needs and breaking those requirements into smaller tasks. For the Grazioso Salvare project, I needed to understand what information the organization was looking for and how the database could be used to make that information easier to access.

I worked with MongoDB to organize and retrieve the animal records, then connected the database to a Python dashboard. I created filtering options for different rescue categories, along with an interactive data table, a breed chart, and a geographical map.

This project was different from some of my previous assignments because it required several technologies to work together instead of focusing on one programming language or individual programming problem. I had to troubleshoot database connections, Python code, dashboard components, and how information was displayed to the user.

In future projects, I would use the same approach by first understanding the client's requirements, examining the available data, planning the database structure, and testing queries before building the application around them. Breaking a larger problem into smaller pieces makes it easier to identify errors and develop a solution that meets the client's needs.

## 3. The Importance of Computer Science

Computer scientists develop technology and software that help people and organizations solve problems, manage information, and make better decisions. Their work matters because technology can make everyday processes more efficient and help businesses use information that would otherwise be difficult to organize and analyze.

The Grazioso Salvare dashboard is an example of how computer science can help an organization accomplish its goals. Instead of manually searching through thousands of animal records, employees can use the dashboard to filter animals based on specific rescue requirements and view important information in one place.

The interactive table, charts, and geographical map make it easier to understand the available data and identify potential animals for different rescue operations. This type of application could save time, reduce manual work, and help employees make more informed decisions.

Working on this project helped me understand how programming, databases, and user interfaces can come together to solve an actual business problem. These are skills I can continue developing and applying in future computer science projects.
