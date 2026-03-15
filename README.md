# Museum of Dory

A Flask web application featuring a digital museum gallery of Dory with individual exhibit pages and a voting system powered by SQLite.

## Features

- Museum-style homepage gallery
- Individual exhibit pages for each photo
- Voting system for favorite Dory photo
- SQLite database for persistent vote tracking
- Custom museum-themed UI design
- Flask backend routing

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja Templates
- Git/GitHub

## How to Run the Project

Clone the repository:

git clone https://github.com/johnnyboyceleste23/museum-of-dory.git

Go into the project folder:

cd museum-of-dory

Install Flask:

pip install flask

Run the app:

python app.py

Open browser:

http://127.0.0.1:5000

## Project Structure

FlaskProject/
│
├── app.py
├── templates/
│   ├── home.html
│   ├── memory1.html
│   └── page2.html
│
├── static/
│   ├── style.css
│   ├── exhibitTheme.css
│   ├── page2style.css
│   └── images/
│
├── requirements.txt
└── .gitignore

## Future Improvements

- Results leaderboard
- Most popular exhibit highlight
- Prevent duplicate voting
- Live vote updates
- User accounts

## Author

Johnny Celeste

Built as a learning project while studying Flask and backend web development.
## Screenshots

### Homepage
![Homepage](screenshots/homepage1.png)
![Homepage](screenshots/homepage2.png)


### Voting Page
![Voting](screenshots/votingpage1.png)
![Voting](screenshots/votingpage2.png)

### Exhibit Page
![Exhibit](screenshots/exhibit1.png)