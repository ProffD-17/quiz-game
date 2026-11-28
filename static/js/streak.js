// global variables
let streak = 0;
let top_streak = 0;

function update_streak() {
    streak_p.innerHTML = 'Streak: ' + streak.toString();
    if (streak > top_streak) {
        top_streak = streak;
        top_streak_p.innerHTML = 'Top streak: ' + top_streak.toString();
        update_streak_db();
    }
}

export function reset_streak() {
    streak = 0;
    update_streak();
}

export function increment_streak() {
    streak = streak + 1; // HOW DOES ++ WORK IN THIS LANGUAGE?!
    update_streak();
}

async function update_streak_db() {
    console.log('ckick')
    const response = await fetch('/update_top_streak', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },   
        body: JSON.stringify({
            user_id: user_id,
            new_top_streak: top_streak
        })
    });
    let res_json = await response.json()
    console.log('Response:    ', res_json);
}

// this is just for testing
const update_streak_btn = document.querySelector('#update-streak');
update_streak_btn.addEventListener('click', update_streak_db);