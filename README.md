# Quiz game

## Description
Test your knowledge with my flashcard style quiz game. Choose a difficulty and optionally a category and see how high you can get your streak.

## How to play
Hosted on pythonanywhere: https://proffd.pythonanywhere.com/

You can make an account to keep track of your top score permanently or just play as a guest. 

Then navigate your way to the homepage using the navbar at the top. Once you are on the homepage decide if you want to do questions by category or just random. Then pick a difficulty and press start quiz. The questions will appear one at a time and you put your answer in then press check. Once you are finnished with the question or want to skip(skipping resets streak) press the next question button. If you are logged in your streak and top streak will be saved when you log in again.

## Features
- Random questions
- Questions by difficulty (1-3)
- Questions by category
- Make an account to keep track of your streak
- Streaks and top streaks are stored permenently in database if you login


## Tools
I used:
- Flask - for managing the routes and connecting to the database and making my own api
- SQLite - storing users and their top streaks
- HTML - basic layout of the page
- CSS(my own this time) - styling things 
- JS - most of the logic and accessing the 3rd party api and my own api
- 3rd party API: Trivia from AnyGuesser Trivia (https://anyguesser.com)


## Screenshots
Some would call the styling 'low effort' or 'low skill' but I call it minimalistic.
![Home page](<readme_screenshots\Screenshot 2026-11-29 162541.png>)
![Random question flashcard](<readme_screenshots\Screenshot 2026-11-29 162614.png>)
![Account page](<readme_screenshots\Screenshot 2026-11-29 162559.png>)


## For reviewers
I find the question trivia api questions really hard and if you do to you can see the answers printed in the console of the dev tools.

If you want to test the account system without making an account you can use the guest account:
- Username: guest
- Password: guest
