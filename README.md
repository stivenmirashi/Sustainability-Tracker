Features:
- Log activities with distance and transport mode
- Automatic carbon footprint calculation
- Interactive **Pie Chart** (emissions breakdown by mode)
- Weekly **Line Chart** (emissions over time)
- SQLite database for persistent activity storage

Libraries needed:
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Jinja2
- Plotly

On the templates folder, there's a file "signup.txt". This is to add a log in and sign up system on the website. I haven't added it as I was busy with university work but the website is a demo either way. If you would like to add a loggin system, please download Passlib and python-jose libraries.

As mentioned, the data displayed on the website as is is fake data, for demo purposes. In order to see the database feature, just comment or delete the fake data on "router.py".

To run the program, open terminal (make sure venv is enabled), and run this command:
//python -m uvicorn app.main:app --reload//

You should see a message saying that the server initiated successfully as well as a link to your website. Bare in mind, the website is hosted on your internet. 

All are free to use and edit as they wish.
All rights for the image used on the website go to Isuru on Adobe Stock (https://stock.adobe.com/uk/search?k=%22half+globe%22&asset_id=947875038)
